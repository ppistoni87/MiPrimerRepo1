# Estrategias y simulaciones

## Resultado

**Ninguna de las cinco estrategias pasó.** El criterio se escribió y se commiteó antes de descargar precios ([preregistro](preregistro.md), commit `a676e17`).

![Curvas de capital](../results/estrategias.png)

| Estrategia | Sharpe neto 2020-2024 | Con costos dobles | Sharpe reserva 2025-2026 | Caída máxima (exploración) | Costo anual | Veredicto |
|---|---|---|---|---|---|---|
| S1 Tendencia | 0,07 | -0,05 | 0,69 | -51% | 2,6% | No pasa |
| S2 Momentum transversal | 0,70 | 0,51 | 1,27 | -15% | 3,3% | No pasa: indistinguible de suerte |
| S3 Carry de funding | 3,97 | 0,44 | **-1,85** | -6% | 5,7% | No pasa: se agotó |
| S4 Reversión 1 día | -2,66 | -4,97 | -1,90 | -89% | 40% | Descartada |
| S5 Tendencia intradía | -2,10 | -4,23 | -2,58 | -81% | 38% | Descartada |
| B0 BTC con volatilidad objetivo | 1,10 | 1,09 | -0,55 | -36% | 0,1% | Referencia |

Datos reales: 924 perpetuos de Binance, incluidos deslistados, con funding, del 1/7/2020 al 30/11/2026.

## Lectura por estrategia

- **S2 es la única que merece más trabajo, y no alcanza.** El mejor de cinco ensayos sin ventaja daría 0,56 por azar; S2 dio 0,70. La probabilidad de que su Sharpe verdadero supere ese umbral es 61%, no 95%. En la reserva se ve mejor de lo que es: un solo token, MYX, subió 298% en un día y aportó 24,8 puntos. Sin sus diez mejores días, el Sharpe de la reserva es **0,00**.
- **S3 muestra por qué hace falta la reserva.** Hasta 2024 el Sharpe era casi 4 y pasaba el filtro estadístico. En 2025-2026 el funding ya no cubre las comisiones. Coincide con la literatura, que reporta la compresión.
- **S4 y S5 prueban que la velocidad no es el problema.** S5 tenía Sharpe bruto de 0,25 y las comisiones lo llevaron a -2,10. S4 ni siquiera ganaba antes de costos.
- **S1 perdió 24% en un día** con exposición de 1x, por un corto en XRP.
- **Comprar BTC le ganó a casi todo hasta 2024** y perdió después. Cualquier estrategia futura se compara contra eso.

## Catálogo de candidatas

Evidencia y enlaces en el [anexo C](anexos/C-estrategias.md).

| Estrategia | Quién paga | Literatura | Prueba propia | Estado |
|---|---|---|---|---|
| Momentum transversal en cripto | Atención minorista, subreacción | Positiva y disputada; una réplica de 2026 dejó un factor similar en Sharpe 0,01 | S2 | **Nueva hipótesis**, con tope por token |
| Tendencia solo long/flat en BTC y ETH | Ciclos de apalancamiento | Positiva y disputada | No probada (S1 es long/short) | **Nueva hipótesis** |
| Carry de funding | El long apalancado | Fuerte hasta 2024, comprimida después | S3 | Apagada; se enciende si el funding neto de costos supera a los bonos del Tesoro |
| Volatilidad objetivo | Nadie: es control de riesgo | Mixta | En todas | Componente, no estrategia |
| Pares, PEAD, intradía en SPY, noticias con LLM | Varios | Débil neta o contaminada | No | Solo investigación |
| Reversión, creación de mercado, arbitraje entre exchanges, venta de opciones, 0DTE | Varios | Negativa a esta escala | S4 | Descartadas |

La reserva 2025-2026 ya se usó. Las próximas hipótesis necesitan una nueva: **datos posteriores al 1/12/2026**.

## Simulaciones de capital a un año

### Con ventaja supuesta (Monte Carlo, 20.000 trayectorias, colas pesadas)

Ruina: tocar menos de USD 300. Sin costo fijo, salvo la última columna.

| Sharpe | Volatilidad | Mediana final | Percentiles 5 a 95 | Prob. de ganar | Prob. de ruina | Alguna semana de +20% | Ganar pagando USD 100/mes |
|---|---|---|---|---|---|---|---|
| -1 | 80% | 332 | 78 a 1.172 | 8% | 55% | 75% | 0% |
| 0 | 40% | 927 | 467 a 1.746 | 42% | 1% | 18% | 0% |
| 0 | 80% | 740 | 175 a 2.607 | 35% | 22% | 82% | 3% |
| 0 | 150% | 340 | 12 a 3.656 | 23% | 63% | 99% | 6% |
| 1 | 40% | 1.383 | 698 a 2.603 | 79% | 0% | 21% | 2% |
| 1 | 80% | 1.648 | 392 a 5.787 | 73% | 6% | 88% | 19% |
| 1 | 150% | 1.532 | 58 a 16.313 | 61% | 33% | 100% | 28% |
| 2 | 80% | 3.664 | 874 a 12.824 | 93% | 2% | 93% | 55% |

- **Sostener 20% semanal durante un año: 0 de 20.000 trayectorias** en cada escenario, incluso con Sharpe 3.
- **Con Sharpe 1, pasar de 80% a 150% de volatilidad baja la mediana** de 1.648 a 1.532 y multiplica la ruina por cinco. Más apalancamiento deja de rendir mucho antes de lo que la intuición sugiere.

### Con retornos reales de S2 (bootstrap por bloques, 5.000 trayectorias)

Retorno medio recortado a la mitad, por el deterioro típico entre backtest y realidad.

| Riesgo | Costo fijo | Mediana final | Prob. de ganar | Prob. de ruina |
|---|---|---|---|---|
| 1x | USD 0 | 1.050 | 61% | 0% |
| 1x | USD 32/mes | 655 | 6% | 0% |
| 1x | USD 100/mes | 0 | 0% | 99% |
| 4x | USD 0 | 990 | 49% | 6% |
| 4x | USD 32/mes | 598 | 29% | 28% |

El costo se debita del capital. Si lo pagás de tu bolsillo, la cuenta de trading se ve mejor, pero tu resultado es el mismo.

## Límites del estudio

- Ejecución al cierre diario, sin impacto ni órdenes parciales. Los mínimos por orden no se modelaron: con USD 1.000, S2 abre 12 posiciones y varias quedan cerca del mínimo.
- El efecto de liquidación dentro del día no está: las caídas reales pueden ser peores.
- Datos de Binance como referencia. Kraken tiene otra liquidez y otra lista.
- Desde 2025 el universo por volumen incluye perpetuos de acciones, metales y ETFs apalancados. S1 y S2 en la reserva no son cripto pura.
- El funding no está ajustado por spread y la pata al contado de S3 usa 10 pb de comisión, más que los 5 del preregistro (conservador).
- En una prueba posterior con 24 variantes de tendencia, la probabilidad de sobreajuste fue 0,23, por encima del tope de 0,10. La mejor variante (14 y 28 días) sostuvo Sharpe 0,89 en la reserva, pero se eligió mirando resultados: no cuenta como evidencia.

## Reproducir

```bash
pip install numpy pandas pyarrow matplotlib pytest
python sim/fetch.py data/raw          # unos 10 minutos
python sim/backtest.py data/raw results/
python sim/robustness.py data/raw results/
python sim/montecarlo.py results/ && python sim/charts.py results/
python -m pytest -q
```
