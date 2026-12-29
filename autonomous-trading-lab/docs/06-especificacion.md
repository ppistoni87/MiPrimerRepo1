# Especificación técnica para Claude Code

Documento de construcción. Lo que no está acá, no se construye. Cada módulo trae su criterio de aceptación.

## 1. Alcance

Motor de trading determinístico para una subcuenta de USD 1.000 en un exchange de perpetuos. Una estrategia a la vez, 1 a 12 instrumentos, decisión diaria o semanal.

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
│   ├── emergency.py    emergency_close(), también lo usa el watchdog
│   ├── audit.py        concilia y calcula; produce el informe que lee el auditor
│   └── main.py         lazo principal, bajo systemd
├── watchdog/           proceso aparte, otro proveedor, su propia clave; atiende Telegram
├── research/           preregistros y ensayos.csv
└── tests/
```

## 3. Contratos

```python
class Side(StrEnum): BUY = "buy"; SELL = "sell"

@dataclass(frozen=True)
class Order:
    client_id: str        # sha256(estrategia|instrumento|fecha_senal|proposito|intento)[:32]
                          # proposito: entrada, stop, salida, emergencia
                          # intento solo sube con el anterior en estado terminal confirmado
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
3. `emergency_close()` nunca pasa por `check`: es la única excepción, y solo puede enviar órdenes `reduce_only` por la cantidad que informa el exchange, no el libro.
4. Entrada nula, NaN, precio menor o igual a cero o reloj desviado: `REJECT`.
5. Una excepción dentro de `check` es `REJECT`.
6. `signal.target` da lo mismo si se altera cualquier dato posterior a t. Ya existe para el backtester: `test_sin_mirar_el_futuro`.

## 4. Gate de riesgo

Orden de evaluación, corta en la primera que falla. Umbrales en `config/risk_policy.toml`.

| # | Regla | Acción |
|---|---|---|
| 1 | Estado distinto de Activo o Reducido | REJECT; cierra `emergency_close()` |
| 2 | Firma de la política o del artefacto inválida | REJECT y Muerto |
| 3 | Dato más viejo que 5 s o reloj desviado más de 500 ms | REJECT |
| 4 | Conciliación de más de 60 s | REJECT. Con diferencias que persisten en dos lecturas: Muerto |
| 5 | Instrumento fuera de la lista o más de 12 abiertos | REJECT |
| 6 | Precio a más de 0,5% del medio | REJECT |
| 7 | Más de 30 órdenes por minuto o 150 por día | REJECT y Pausa |
| 8 | Nocional, exposición bruta o por instrumento (35% BTC y ETH; 15% long y 5% short en el resto) | REDUCE al límite |
| 9 | Distancia a liquidación menor a 35% | REDUCE o REJECT |
| 10 | Funding adverso mayor a 30% anual | REJECT si abre |
| 11 | Cantidad final bajo el mínimo del exchange | REJECT, se registra el desvío |

## 5. Ejecutor

- Persistir la intención antes de enviar. Al reiniciar, resolver toda intención abierta consultando por `client_id`.
- Timeout: consultar, nunca reenviar sin saber.
- Orden límite al mejor precio contrario más 5 pb. Sin ejecución en 30 s, cancelar y recalcular, hasta 3 veces.
- Tras cada apertura, un stop residente en el exchange con `reduce_only`. Distancia: 4 veces la volatilidad diaria, entre 8% y 25%. Si no queda confirmado en 10 s, cerrar.
- El corte automático del exchange (60 s) se arma **solo mientras hay entradas pendientes** y se desarma al confirmar los stops. Cancela órdenes, no cierra posiciones, y puede llevarse los stops: si quedara armado con posiciones abiertas, una caída del motor las dejaría desnudas. Confirmar en testnet si cancela stops.
- Al arrancar, consultar permisos de la clave. Si puede retirar o transferir, abortar.

## 6. Kill switch y watchdog

`emergency_close()`: cancelar entradas, leer posiciones del exchange, cerrar con `reduce_only` a mercado, verificar que quede en cero, cancelar stops, registrar. Repite hasta lograrlo y avisa en cada intento. Los stops se cancelan al final.

| Disparador | Quién | Tiempo hasta empezar a cerrar |
|---|---|---|
| `/halt` por Telegram, solo desde el chat autorizado | **Watchdog**, para que funcione con el motor colgado | < 10 s |
| Caída de 25%, capital de USD 600, conciliación rota, firma inválida | Motor | < 10 s |
| 120 s sin acuse del watchdog | Motor | 120 s |
| 180 s sin latido del motor | Watchdog | 180 s |
| 7 días sin confirmación humana | Motor | – |

**Protocolo de latido.** Cada 15 s el motor envía `{seq, ts, estado, posiciones, firma HMAC}` y espera un acuse. Como el motor se detiene a los 120 s y el watchdog actúa a los 180, nunca operan a la vez. Antes de abrir, el motor exige un acuse de menos de 30 s. Si el motor encuentra una posición cerrada que él no cerró, y no fue un stop propio, pasa a Muerto y no reabre. Muerto queda en disco y sobrevive a reinicios.

El watchdog verifica al arrancar que su clave tampoco puede retirar ni transferir. Rearmar exige un comando local en el VPS. Telegram solo puede detener.

## 6 bis. Firma y artefactos

`strategy.lock.json`:

```json
{"strategy": "nombre", "git_commit": "...", "code_sha256": "...", "params": {}, "universe": [],
 "preregistro": "research/....md", "gates": {"G1": "informe", "G2": null}, "valid_until": "AAAA-MM-DD"}
```

Una persona firma este archivo y `risk_policy.toml` fuera del equipo de desarrollo (`ssh-keygen -Y sign`, llave física). La clave pública vive en el VPS, propiedad de root, y el motor corre con un usuario sin permiso de escritura sobre ella. Sin firma válida no arranca.

## 7. Datos

Tablas de SQLite, solo inserción: `events(id, ts, type, payload_json, prev_sha256, sha256)`, y vistas derivadas `orders`, `fills`, `funding`, `equity`, `decisions`. El hash encadenado detecta edición posterior; el último hash se envía cada día por Telegram como ancla externa. Exportación mensual a CSV para el contador, con tipo de cambio.

## 8. Seguridad

- Clave del motor: trading sí, retiro y transferencia no, IP fija, subcuenta. Se carga con `systemd-creds`, no por variable de entorno.
- La reserva se guarda fuera del equipo donde corre Claude. El hook y las reglas `deny` son solo segunda capa.
- El equipo de desarrollo y Claude no tienen la clave ni ruta de red al VPS de producción. El despliegue lo hace una persona.
- Dependencias con hash (`uv lock`), 14 días de espera antes de actualizar, sin repositorios de bots clonados. En enero de 2026 los clientes oficiales de dYdX en PyPI y npm se publicaron con código malicioso.
- Correo exclusivo, llave física o passkey en el exchange y lista blanca de direcciones de retiro con demora.
- El VPS sin puertos abiertos salvo SSH por clave.

## 9. Validación

Proceso en la skill [`atl-validacion`](../.claude/skills/atl-validacion/SKILL.md). Resumen de puertas:

| Puerta | Qué prueba | Qué no prueba |
|---|---|---|
| G1 Backtest, con topes, stops, cortes y mínimos de la política | Que la ventaja no se explica por azar ni por los costos | Que siga existiendo |
| G2 Reserva, 6 meses de datos posteriores al 1/12/2026 | Que no fue sobreajuste | Que sobreviva a otro régimen |
| G3 Paper, 60 días, en paralelo con G2 | Que el motor ejecuta como el modelo | Ventaja ni costo real |
| G4 Capital mínimo, 90 días | Costos y ejecución reales | Ventaja, salvo Sharpe mayor a 3,3 |

**Walk-forward.** Estrategia sin parámetros ajustados: reporte por año. Con ajuste: ventana de 24 meses, prueba de 3, purga y embargo iguales al horizonte de la señal, y PBO sobre todas las variantes.

## 10. Instrucciones para Claude Code

Abrir la sesión dentro de `autonomous-trading-lab/`, para que carguen agentes, skills y hook. Una tarea del [roadmap](05-presupuesto-y-roadmap.md) por sesión:

> Implementá la tarea E2-T3 de docs/05-presupuesto-y-roadmap.md con el agente ingeniero-motor. Escribí primero los tests de sus criterios de aceptación. No cierres hasta que corran y pegues la salida. Después pasala por revisor-adversarial.

Desarrollo con la suscripción Max. Los procesos desatendidos (`auditor-operativo`) con API key de la organización vinculada, cubierta por los créditos incluidos en Max, y sin recarga automática: así el crédito funciona como tope.
