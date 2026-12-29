# Preregistro del estudio exploratorio

Escrito y commiteado ANTES de descargar precios y ver resultados. Lo que se cambie después se declara en "Desvíos".

**Datos.** Perpetuos USDT-M de Binance, velas diarias y funding real, bucket público oficial `data.binance.vision`, incluidos los símbolos deslistados. Se usan como proxy de mercado, no como recomendación de exchange.
**Período.** Exploración: 2020-07-01 a 2024-12-31. Reserva (holdout): 2025-01-01 en adelante, se mira una sola vez.
**Universo.** Cada lunes, símbolos con 60 o más días de historia, ordenados por volumen mediano en USD de los 30 días previos. Se excluyen stablecoins e índices.
**Ejecución.** Señal con cierre de t, operación al cierre de t, retorno desde t+1. Funding cobrado o pagado según signo.
**Costos por lado.** Taker 5 bps + deslizamiento 3 bps en las 5 más líquidas, 8 bps en el resto. Sensibilidad 0,5x, 1x, 2x.
**Riesgo.** Volatilidad objetivo 20% anual ex ante (EWMA, vida media 30 días), apalancamiento bruto máximo 2x.

| ID | Estrategia | Parámetros fijos |
|---|---|---|
| S1 | Tendencia (TSMOM) | Top 10. Promedio del signo de retornos a 7, 28 y 90 días. Rebalanceo semanal |
| S2 | Momentum de corte transversal | Top 30. Long quintil superior, short inferior, 28 días. Semanal |
| S3 | Carry de funding neutral a delta | Top 10. Long spot y short perp si el funding medio de 7 días supera 10% anual. Semanal. Costos en ambas patas |
| S4 | Reversión de 1 día | Top 30. Long peores 6, short mejores 6. Diario |
| S5 | Tendencia intradía | BTC, ETH y SOL en velas de 1 h. Signo del retorno a 24 h. Rebalanceo horario |
| B0 | Referencia | BTC comprado, misma volatilidad objetivo |

**Criterio.** Son 5 ensayos: Sharpe deflactado (Bailey y López de Prado) con N=5. Pasa a paper trading solo si en exploración: Sharpe neto > 0 con costos 2x, DSR >= 0,95 y Sharpe del holdout > 0. No se optimiza ningún parámetro.

## Desvíos (agregado después de ver resultados)

- S3: comisión al contado de 10 pb en vez de 5, por tarifa real. Cada pata usa 0,75x del capital, no la volatilidad objetivo: con su volatilidad cercana a 2%, el objetivo de 20% habría exigido apalancarla al máximo.
- El DSR con dispersión entre estrategias muy distintas resulta demasiado exigente. Se informa también contra la dispersión nula (`results/robustez.json`). La conclusión no cambia: S2 obtiene 0,61 y S3 falla en la reserva.
- DSR preregistrado, con dispersión real entre ensayos: S1 0,00; S2 0,00; S3 0,96; S4 0,00; S5 0,00.
- S1 pondera por volatilidad inversa. S5 reparte un tercio por activo sin escalar la cartera y cobra 8 pb a los tres. S3 excluye los perpetuos cuyo nombre no coincide con el del mercado al contado (por ejemplo, `1000PEPE`). Nada de esto estaba escrito.
- La reserva se debía mirar una sola vez. Los diagnósticos de `robustness.py` la volvieron a usar, así que quedó gastada.
- La grilla de 24 variantes y las pruebas sin mejores días son posteriores. No deciden nada.
