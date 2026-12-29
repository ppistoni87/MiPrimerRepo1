# Especificación técnica para Claude Code

Documento de construcción. Lo que no está acá, no se construye. Cada módulo trae su criterio de aceptación.

## 1. Alcance

Motor de trading determinístico para una subcuenta de USD 1.000 en un exchange de perpetuos. Una estrategia a la vez, 1 a 10 instrumentos, decisión diaria o semanal.

**Fuera de alcance:** LLM en vivo, alta frecuencia, opciones, varios exchanges, panel web, dinero de terceros, retiros y recargas automáticas.

## 2. Estructura

```
autonomous-trading-lab/
├── .claude/            agentes, skills, hook y permisos   (hecho)
├── config/
│   ├── risk_policy.toml                                   (hecho, estado "borrador")
│   └── strategy.lock.json   artefacto firmado: código, parámetros, hash
├── sim/                backtest, Monte Carlo, validación  (hecho)
├── engine/
│   ├── feed.py         velas y libro, control de frescura
│   ├── signal.py       función pura: historia -> posición objetivo
│   ├── gate.py         función pura: (orden, estado, política) -> decisión
│   ├── executor.py     único módulo que importa el cliente del exchange
│   ├── reconcile.py    libro contra exchange
│   ├── ledger.py       SQLite WAL, solo agrega, encadenado por hash
│   ├── state.py        máquina de estados de cortes
│   └── main.py         lazo principal, bajo systemd
├── watchdog/           proceso aparte, otro proveedor, su propia clave
├── research/           preregistros y ensayos.csv
└── tests/
```

## 3. Contratos

```python
class Side(StrEnum): BUY = "buy"; SELL = "sell"

@dataclass(frozen=True)
class Order:
    client_id: str        # sha256(estrategia|instrumento|fecha_senal|intento)[:32]: reintentar no duplica
    symbol: str
    side: Side
    qty: Decimal          # siempre Decimal, nunca float
    limit_price: Decimal  # nunca a mercado, salvo el cierre de emergencia
    reduce_only: bool
    signal_ts: datetime

@dataclass(frozen=True)
class Decision:
    verdict: Literal["APPROVE", "REDUCE", "REJECT"]
    qty: Decimal          # menor o igual a la pedida
    rule: str             # regla que decidió
    policy_sha256: str

def check(order: Order, state: AccountState, policy: Policy, now: datetime) -> Decision: ...
def target(history: MarketHistory, params: Params) -> dict[str, Decimal]: ...
```

**Invariantes, con tests basados en propiedades (`hypothesis`):**

1. `check` nunca devuelve una cantidad mayor a la pedida.
2. Después de ejecutar cualquier secuencia aprobada, la exposición bruta y por instrumento queda dentro del límite.
3. Una orden `reduce_only` que baja exposición se aprueba en todo estado, menos con datos viejos fuera de emergencia.
4. Entrada nula, NaN, precio menor o igual a cero o reloj desviado: `REJECT`.
5. Una excepción dentro de `check` es `REJECT`.
6. `signal.target` da lo mismo si se altera cualquier dato posterior a t. Ya existe para el backtester: `test_sin_mirar_el_futuro`.

## 4. Gate de riesgo

Orden de evaluación, corta en la primera que falla. Umbrales en `config/risk_policy.toml`.

| # | Regla | Acción |
|---|---|---|
| 1 | Estado distinto de Activo o Reducido | Solo `reduce_only` |
| 2 | Hash de la política o del artefacto no coincide con el firmado | REJECT y Muerto |
| 3 | Dato más viejo que 5 s o reloj desviado más de 500 ms | REJECT |
| 4 | Última conciliación con diferencias o de más de 60 s | REJECT |
| 5 | Instrumento fuera de la lista | REJECT |
| 6 | Precio a más de 0,5% del medio | REJECT |
| 7 | Más de 6 órdenes por minuto o 40 por día | REJECT y PausaDia |
| 8 | Nocional, exposición bruta o por instrumento (35% BTC y ETH; 15% long y 5% short en el resto) | REDUCE al límite |
| 9 | Distancia a liquidación menor a 35% | REDUCE o REJECT |
| 10 | Funding adverso mayor a 30% anual | REJECT si abre |
| 11 | Cantidad final bajo el mínimo del exchange | REJECT, se registra el desvío |

## 5. Ejecutor

- Persistir la intención antes de enviar. Al reiniciar, resolver toda intención abierta consultando por `client_id`.
- Timeout: consultar, nunca reenviar sin saber.
- Orden límite al mejor precio contrario más 5 pb. Sin ejecución en 30 s, cancelar y recalcular, hasta 3 veces.
- Tras cada apertura, un stop residente en el exchange con `reduce_only`. Si no queda confirmado en 10 s, cerrar.
- Renovar el corte automático de órdenes del exchange cada 15 a 20 s, con 60 s de vencimiento. Cancela órdenes, **no cierra posiciones**, y puede llevarse también el stop: después de un corte se vuelve a verificar.
- Al arrancar, consultar permisos de la clave. Si puede retirar o transferir, abortar.

## 6. Kill switch

| Disparador | Quién | Acción | Tiempo |
|---|---|---|---|
| `/halt` por Telegram, solo desde el chat autorizado | Persona | Cancelar y cerrar | < 5 s |
| Caída de 25%, conciliación rota, hash inválido | Motor | Cancelar y cerrar | < 5 s |
| 60 s sin latido | Exchange | Cancelar órdenes | 60 s |
| 5 min sin latido | Watchdog | Cancelar y cerrar con su propia clave | < 5 min 30 s |
| 7 días sin confirmación humana | Motor | Cerrar y esperar | – |

Rearmar exige un comando local firmado. Telegram solo puede detener, nunca armar.

## 7. Datos

Tablas de SQLite, solo inserción: `events(id, ts, type, payload_json, prev_sha256, sha256)`, y vistas derivadas `orders`, `fills`, `funding`, `equity`, `decisions`. El hash encadenado detecta edición posterior; el último hash se envía cada día por Telegram como ancla externa. Exportación mensual a CSV para el contador, con tipo de cambio.

## 8. Seguridad

- Clave del motor: trading sí, retiro y transferencia no, IP fija, subcuenta. Se carga con `systemd-creds`, no por variable de entorno.
- El equipo de desarrollo y Claude no tienen la clave ni ruta de red al VPS de producción. El despliegue lo hace una persona.
- Dependencias con hash (`uv lock`), 14 días de espera antes de actualizar, sin repositorios de bots clonados. En enero de 2026 los clientes oficiales de dYdX en PyPI y npm se publicaron con código malicioso.
- Correo exclusivo, llave física o passkey en el exchange y lista blanca de direcciones de retiro con demora.
- El VPS sin puertos abiertos salvo SSH por clave.

## 9. Validación

Proceso en la skill [`atl-validacion`](../.claude/skills/atl-validacion/SKILL.md). Resumen de puertas:

| Puerta | Qué prueba | Qué no prueba |
|---|---|---|
| G1 Backtest | Que la ventaja no se explica por azar ni por los costos | Que siga existiendo |
| G2 Reserva | Que no fue sobreajuste | Que sobreviva a otro régimen |
| G3 Paper, 60 días y 100 órdenes | Que el motor ejecuta como el modelo | Ventaja |
| G4 Capital mínimo, 90 días | Costos y ejecución reales | Ventaja, salvo Sharpe mayor a 3,3 |

**Walk-forward.** Estrategia sin parámetros ajustados: reporte por año. Con ajuste: ventana de 24 meses, prueba de 3, purga y embargo iguales al horizonte de la señal, y PBO sobre todas las variantes.

## 10. Instrucciones para Claude Code

Abrir la sesión dentro de `autonomous-trading-lab/`, para que carguen agentes, skills y hook. Una tarea del [roadmap](05-presupuesto-y-roadmap.md) por sesión:

> Implementá la tarea E2-T3 de docs/05-presupuesto-y-roadmap.md con el agente ingeniero-motor. Escribí primero los tests de sus criterios de aceptación. No cierres hasta que corran y pegues la salida. Después pasala por revisor-adversarial.

Desarrollo con la suscripción Max. Los procesos desatendidos (`auditor-operativo`) con API key de la organización vinculada, cubierta por los créditos incluidos en Max, y sin recarga automática: así el crédito funciona como tope.
