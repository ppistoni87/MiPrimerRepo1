# Presupuesto y roadmap

## Presupuesto

| Concepto | Original | Investigación y construcción | Paper y capital mínimo | Nota |
|---|---|---|---|---|
| API de IA | 50 | 0 | 0 | Max incluye USD 100 mensuales de créditos de API. Hay que reclamarlos y no se acumulan |
| Servidor | 25 | 0 | 12 | 2 GB, fuera de EE. UU. |
| Watchdog, otro proveedor | – | 0 | 6 | 1 GB |
| Base de datos | 10 | 0 | 0 | SQLite |
| Monitoreo | 5 | 0 | 0 | Healthchecks.io y Telegram |
| Copias | – | 0 | 2 | Cifradas, en otro proveedor |
| Contingencia | 10 | 0 | 0 | Por evento, hasta el tope |
| **Total por mes (USD)** | **100** | **0** | **20** | Tope: 30 |

No incluye: Claude Max (USD 100, ya contratado), comisiones, funding, costo de entrada del capital (USD 58 a 77 por la vía en pesos) ni contador. Precios de servidores vistos en resumen: confirmarlos al contratar.

**Capital para que el costo de USD 20 no pase de un cuarto del retorno esperado**, suponiendo 5% neto anual: USD 19.200. Con USD 1.000 no se cumple nunca. Es matrícula, no inversión.

## Regla de cierre

El experimento se cierra si pasa cualquiera de estas cosas:

1. Tres hipótesis nuevas preregistradas sin pasar G1 y G2.
2. El capital baja a USD 600 o la caída llega a 25% y el informe no encuentra una causa corregible.
3. Ningún exchange confirma derivados para tu cuenta.

## Roadmap

Las puertas mandan, no el calendario. G3 y G4 suman al menos 150 días de espera por más rápido que se construya. E1 y E2 corren en paralelo.

```mermaid
flowchart LR
  E0[E0 Decisiones] --> E1[E1 Investigación]
  E0 --> E2[E2 Motor en testnet]
  E1 --> G12{G1 y G2}
  G12 -- no --> E1
  G12 -- 3 fallas --> FIN[Cierre]
  G12 -- sí --> E4
  E2 --> E3[E3 Seguridad y watchdog] --> E4[E4 Paper 60 días]
  E4 --> G3{G3} -- sí --> E5[E5 Capital mínimo 90 días]
  E5 --> G4{G4} -- sí --> ESC[Decidir escala]
```

### E0. Decisiones y confirmaciones (persona)

| Tarea | Depende de | Criterio de aceptación |
|---|---|---|
| E0-T1 Confirmar derivados en Kraken, y si no en Binance | – | Captura del menú habilitado, sin VPN, y mínimos leídos por API |
| E0-T2 Leer la cláusula de saldo negativo | T1 | Cláusula copiada al repo con fecha |
| E0-T3 Consultar a Anthropic por uso en cuenta propia | – | Respuesta escrita. Sin respuesta, se mantiene el diseño sin LLM en vivo |
| E0-T4 Consultar al contador | – | Tratamiento de perpetuos y formato de exportación definidos |
| E0-T5 Aceptar o cambiar la regla de cierre y la política | – | `risk_policy.toml` firmado |
| E0-T6 Reclamar créditos de API, sin recarga automática | – | Saldo visible en la consola |

### E1. Investigación

| Tarea | Depende de | Criterio de aceptación |
|---|---|---|
| E1-T1 `research/ensayos.csv` con los 5 ensayos y las 24 variantes | – | 29 filas; lo lee `dsr` |
| E1-T2 Mínimos por orden y lotes en el backtester | – | Test: con USD 1.000 ninguna orden simulada queda bajo el mínimo |
| E1-T3 Hipótesis: momentum transversal con tope por token y universo solo cripto | T1, T2 | Preregistro commiteado antes de correr; G1 informado |
| E1-T4 Hipótesis: tendencia long/flat en BTC y ETH | T1, T2 | Ídem |
| E1-T5 Tercera hipótesis, a elección | T3, T4 | Ídem; dispara la regla de cierre si falla |
| E1-T6 Revisión adversarial de cada resultado | T3 a T5 | Informe con veredicto y números reproducidos |

### E2. Motor

| Tarea | Depende de | Criterio de aceptación |
|---|---|---|
| E2-T1 Libro SQLite encadenado | – | Alterar una fila rompe la verificación; sobrevive a `kill -9` en medio de una escritura |
| E2-T2 Datos y control de frescura | – | Con vela de más de 5 s o reloj desviado, no hay señal |
| E2-T3 Gate de riesgo | T1 | Invariantes 1 a 5 con 10.000 casos generados; cobertura de ramas 100% |
| E2-T4 Ejecutor idempotente en testnet | T1, T3 | 100 reinicios forzados: 0 órdenes duplicadas, 0 posiciones sin stop |
| E2-T5 Conciliador | T4 | Detecta posición, orden y saldo alterados a mano en menos de 60 s |
| E2-T6 Máquina de estados | T3 | Cada transición del diagrama tiene test; ninguna rearma sola desde Muerto |
| E2-T7 Paridad con el backtester | T2 | Misma historia, mismas posiciones objetivo, diferencia 0 |

### E3. Seguridad y watchdog

| Tarea | Depende de | Criterio de aceptación |
|---|---|---|
| E3-T1 Verificación de permisos de la clave | E2-T4 | Con permiso de retiro, el motor no arranca |
| E3-T2 Watchdog en otro proveedor | E2-T4 | VPS apagado: posición cerrada en menos de 5 min 30 s |
| E3-T3 `/halt` por Telegram | E2-T6 | Cierre en menos de 5 s; un chat no autorizado no produce efecto |
| E3-T4 Dependencias con hash y despliegue humano | – | Una dependencia sin hash rompe el CI |
| E3-T5 Runbook y simulacros | T1 a T3 | 5 simulacros: red caída, exchange caído, disco lleno, clave revocada, dato corrupto |
| E3-T6 Exportación contable | E2-T1 | CSV conciliado contra el exchange, con tipo de cambio |

### E4. Paper (G3) y E5. Capital mínimo (G4)

| Tarea | Depende de | Criterio de aceptación |
|---|---|---|
| E4-T1 60 días y 100 órdenes | E1 con G1 y G2, E3 | Condiciones G3 de la skill `atl-validacion` |
| E5-T1 Depósito y **retiro** de prueba | E4-T1, E0 | Ida y vuelta completa con el monto mínimo |
| E5-T2 90 días con USD 1.000 y riesgo a la mitad | E5-T1 | Condiciones G4; revisión semanal de 15 minutos |
| E5-T3 Decidir: cerrar, seguir igual o escalar | E5-T2 | Decisión escrita por una persona, con la economía de este documento |
