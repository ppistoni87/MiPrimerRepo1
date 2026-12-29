# Preregistro: la estrategia que menos pierde

Escrito y commiteado antes de correr. Objetivo del inversor: costo fijo mínimo (USD 100 es tope, no meta) y la menor pérdida posible.

**Contaminación declarada.** Ya se vieron los datos de 2020 a 2026. H1 deriva de S2. Todo lo de abajo es exploración; la única reserva válida son datos posteriores al 1/12/2026.

**Quién paga.** H1: compradores tardíos por atención minorista. H2: ciclos de apalancamiento, más la prima por tener BTC y ETH. H3: ninguna fuente nueva, solo diversificación.

| ID | Regla, parámetros fijos |
|---|---|
| H1 Momentum transversal acotado | Perpetuos. Top 20 por volumen de 30 días, solo activos con par al contado en Binance en esa fecha (deja afuera acciones, metales y tokens sin contado) y sin PAXG ni XAUT. Long 6 mejores y short 6 peores a 28 días, 5% del capital cada uno como máximo. Semanal |
| H2 Tendencia sin deuda | **Al contado**, sin derivados. BTC y ETH. Peso: promedio de (retorno a 28 días > 0) y (retorno a 90 días > 0), por volatilidad inversa, máximo 35% cada uno. Semanal. Resto en efectivo, sin interés |
| H3 Combinación | 50% del capital en H1 y 50% en H2 |

**Política aplicada.** Volatilidad objetivo 20%, bruto máximo 1x, stops de 4 veces la volatilidad diaria (8% a 25%) disparados con máximo y mínimo del día y ejecutados 2% peor, cortes de 3% diario, 7% semanal, 12% y 25%. Órdenes de menos de USD 5 no se envían (USD 50 en el perpetuo de BTC).
**Costos por lado.** Perpetuo 8 pb en las 5 más líquidas y 13 pb el resto; contado 13 pb. Funding real.
**Ensayos.** Con estos 3, el total es 32.
**G1.** Sharpe neto > 0 con costos dobles; PSR >= 0,95 contra el máximo esperado por azar de 32 ensayos; mayoría de años positivos; positiva quitando 10 mejores y 10 peores días y sin su mejor activo.
**Orden de preferencia si ninguna pasa.** Menor percentil 5 de pérdida a un año, bootstrap con retorno medio recortado a la mitad.
**Además.** Probabilidad de promediar 10%, 20% y 100% semanal con la mejor, a distintos apalancamientos. Es una medición, no una estrategia.
