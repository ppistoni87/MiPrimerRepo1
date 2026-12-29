# La estrategia que menos pierde, y la chance de tu objetivo

Fecha: 29/12/2026. Reglas escritas antes de correr: [preregistro](../research/2026-12-29-menor-perdida.md), commit `0f8232d`.

## Resultado

**Ninguna de las tres pasó G1.** El mejor de 32 ensayos sin ventaja daría un Sharpe de 0,83 por azar. La mejor de estas llegó a 0,55.

| | H1 Momentum acotado | H2 Tendencia BTC/ETH al contado | H3 Mitad y mitad |
|---|---|---|---|
| Sharpe neto 2020-2026, con política | -0,46 | **0,55** | 0,25 |
| Sharpe con costos dobles | -0,49 | 0,50 | 0,21 |
| Retorno anual compuesto | -3,1% | **5,8%** | 1,5% |
| Caída máxima | -25% (cortada en agosto de 2023) | -24% | -19% |
| Años positivos | 0 de 7 | 5 de 7 | 5 de 7 |
| Sharpe desde 2025 | sin operar | **-0,50** | -0,50 |
| Un año, retorno recortado a la mitad: mediana | 971 | 1.015 | 1.003 |
| Percentil 5 | 884 | 831 | **897** |
| Probabilidad de ganar | 28% | **55%** | 51% |

Sin costo fijo mensual. Con USD 20 por mes, la chance de ganar con H2 baja de 55% a 8%; con USD 5, a 37%.

## Recomendación

El criterio preregistrado (menor pérdida en el percentil 5) elige H3 por poco. **Elijo H2 con la mitad del capital**, y lo declaro como decisión posterior: percentil 5 de 913 y mediana de 1.009, ambos mejores que H3, y sin derivados.

- **No puede generar deuda.** Es compra al contado, sin margen.
- **No necesita que un exchange te habilite derivados.**
- **Cuesta cerca de USD 0 por mes.** Decide una vez por semana: no hace falta servidor permanente ni agentes. El stop queda en el exchange.
- **No le gana a comprar BTC** con la misma volatilidad objetivo (Sharpe 0,60 en perpetuo). Lo que ofrece es salir del mercado en las caídas largas.
- **Viene perdiendo.** Desde 2025 acumula -7,6%.

No operar pierde menos que cualquiera de las tres. H2 es la mejor opción solo si querés estar en el juego.

## Qué tan probable es 10% semanal

Se cuenta como éxito tocar la meta **en cualquier momento** y retirarse ahí. En un juego sin ventaja hay un techo matemático que ninguna estrategia supera: 1 dividido el múltiplo buscado.

| Meta | Plazo | Multiplicar por | Techo sin ventaja | Simulado, sin ventaja | Simulado, con la ventaja histórica completa de H2 |
|---|---|---|---|---|---|
| 10% semanal | 4 semanas | 1,5 | 68% | 47% | 45% |
| 10% semanal | 12 semanas | 3,1 | 32% | 24% | 31% |
| 10% semanal | 26 semanas | 12 | 8% | 7% | 17% |
| 10% semanal | 52 semanas | 142 | 0,7% | 0,6% | 4% |
| 20% semanal | 52 semanas | 13.105 | 0,008% | 0% | 0,1% |
| 100% semanal | 4 semanas | 16 | 6% | 0,1% | 2% |
| 100% semanal | 12 semanas | 4.096 | 0,02% | 0% | 0,01% |

Cada celda usa el apalancamiento que más favorece la meta, casi siempre 400% de volatilidad anual, unas 34 veces el tamaño de H2. **Con ese apalancamiento, al año el 97% a 98% de las cuentas perdió más del 80% en algún momento.** No incluye funding, comisiones extra ni liquidación dentro del día, así que la realidad es peor. La última columna es optimista: usa la ventaja sin recortar, y esa ventaja no pasó la validación.

**Operar más rápido baja estas chances.** Cada vuelta paga entre 0,09% y 0,12% del nocional. La prueba intradía S5 pasó de Sharpe 0,25 a -2,10 solo por comisiones.

## Lo que aprendimos de los stops

H1 sin política daba 0,41; con stops y cortes, -0,46. La causa es el stop en altcoins: se dispara cientos de veces y cada salida cuesta deslizamiento. Con salida perfecta el Sharpe sería 0,02. En altcoins, el control de riesgo necesario se lleva la ventaja que había.

## Consecuencia

La regla de cierre que propuse decía: tres hipótesis nuevas sin pasar, se cierra. **Se cumplió.** Según esa regla no se construye el motor autónomo ni se fondea para operar derivados. Lo razonable que queda es seguir H2 en simulación, a costo cero, y mirarla el 1/6/2027 con datos que nadie vio.

## Límites

- H1 deriva de una estrategia ya vista en los mismos datos, y todo este período es exploración.
- Los stops de H2 usan máximos y mínimos del perpetuo como aproximación del contado.
- El stop se ejecuta 2% peor que su nivel, supuesto conservador para BTC y optimista para una altcoin en pánico.
- El efectivo no rinde interés.

Reproducir: `python sim/fetch_ohlc.py data/raw simbolos.txt`, `python sim/policy_backtest.py data/raw results/` y `python sim/target.py results/`.
