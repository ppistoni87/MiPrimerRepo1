> Investigación de un subagente, sin editar. El veredicto final, con prueba propia, está en docs/04-estrategias-y-simulaciones.md.

# Catálogo de estrategias cuantitativas candidatas (USD 1.000, minorista)

Fecha: 2026-12-29. Sin operaciones reales.

**Etiquetas.**
- [Leído]: documento abierto. **Ninguna cifra lo lleva**: el proxy bloqueó arXiv y la descarga directa del resto de los sitios probados.
- [Snippet]: la cifra figura en el resultado del buscador para la URL citada. El buscador resume, así que puede haber errores de contexto.
- [CP]: abreviatura de [Conocimiento previo sin verificar].
- [Cálculo]: cuenta propia reproducible.

Antes de usar una cifra [Snippet] como parámetro de diseño hay que abrir el paper.

## 1. Conclusión

1. Ninguna estrategia revisada respalda, ni de cerca, 20% semanal.
2. La única familia que merece llegar a paper trading como **candidata** es tendencia (time-series momentum) de baja rotación con sizing por volatilidad. Su evidencia está discutida: la expectativa prudente es un Sharpe neto de 0,3 a 0,5 (juicio propio).
3. El carry cripto tuvo la mejor evidencia histórica, pero se comprimió. Queda como **oportunista**, activado por umbral.
4. No encontré evidencia robusta de alfa neto de agentes LLM. El LLM debe investigar y clasificar, no decidir órdenes.
5. Con USD 1.000 el retorno en dólares es irrelevante frente a USD 100 mensuales de costo operativo, que equivalen a 120% anual del capital [Cálculo]. El experimento compra aprendizaje, no renta.

## 2. Catálogo

### 2.1 Resumen y veredicto

| # | Estrategia | Quién paga / por qué persiste (hipótesis) | Viabilidad con USD 1.000 | Veredicto |
|---|---|---|---|---|
| 1 | Time-series momentum (TSMOM), diario/semanal | Subreacción, coberturistas y flujos lentos | Cripto spot/perp fraccionable: sí. Futuros diversificados: no, por tamaño de contrato | **Candidata** |
| 2 | Tendencia cripto long/flat (BTC, ETH y pocas líquidas) | Atención minorista y ciclos de apalancamiento | Sí | **Candidata** (misma apuesta que 1) |
| 3 | Vol targeting | Nadie: es control de riesgo, no alfa | Sí | **Candidata como overlay**, sin atribuirle retorno |
| 4 | Funding/basis carry cripto | Paga el long apalancado; persiste por límites de margen y capital | Sí, con dos patas y riesgo de venue | **Candidata condicional** a un umbral neto |
| 5 | Momentum cross-sectional cripto | Atención y subreacción | Muchas patas chicas; short de altcoins caro | **Solo research** |
| 6 | Momentum cross-sectional en acciones | Subreacción; el riesgo son los crashes | No replicable long/short con cientos de acciones | **Solo research** |
| 7 | Pares / stat arb | Demandantes de liquidez | Los costos dominan | **Solo research** |
| 8 | Intraday momentum SPY / ORB | Rebalanceos y cobertura gamma | Restringida por tamaño, comisión mínima y reglas de cuenta | **Solo research** |
| 9 | Reversión de corto plazo | Pago por proveer liquidez | Rotación incompatible con comisión taker | **Descartar** |
| 10 | Venta de volatilidad / opciones | Comprador de seguro | Cola izquierda y contrato grande | **Descartar** |
| 11 | 0DTE | El minorista paga el spread | Ídem | **Descartar** |
| 12 | PEAD | Atención limitada | Requiere canasta amplia; vigencia disputada | **Solo research** |
| 13 | Market making | Taker desinformado | Con 100-500 ms se sufre selección adversa | **Descartar** |
| 14 | Arbitraje entre exchanges | Segmentación de capital | Capital prefondeado partido y latencia | **Descartar** |
| 15 | Noticias/sentimiento con LLM | Difusión lenta de información | Rotación alta, backtest contaminado | **Solo research** (forward test) |

### 2.2 Evidencia por estrategia

**1. TSMOM.**
- Moskowitz, Ooi y Pedersen (2012), "Time Series Momentum", JFE. Cubre 58 instrumentos y halla retornos anormales sustanciales con mejor desempeño en extremos [Snippet: https://papers.ssrn.com/abstract=2089463]. No verifiqué su Sharpe agregado.
- Hurst, Ooi y Pedersen (2017), "A Century of Evidence on Trend-Following": 67 mercados, 1880-2016, Sharpe promedio **por mercado** ≈0,4 [Snippet: https://alphaarchitect.com/time-series-momentum-aka-trend-following-the-historical-evidence/]. Un blog cita 0,76 neto, pero no confirmé a qué cartera corresponde.
- **Crítica 1.** Huang, Li, Wang y Zhou (2020), JFE 135(3): por activo hay poco soporte dentro y fuera de muestra. El t agrupado no supera los valores críticos de bootstrap. La estrategia rinde parecido a otra basada en la media histórica, que no requiere predictibilidad [Snippet: https://profiles.wustl.edu/en/publications/time-series-momentum-is-it-there/].
- **Crítica 2.** Kim, Tse y Wald (2016): el resultado proviene en gran parte del escalado por volatilidad [Snippet: https://econpapers.repec.org/RePEc:eee:finmar:v:30:y:2016:i:c:p:103-124].
- **En vivo.** SG Trend Index: +2,6% en 2024 y -10,48% hasta el 26/6/2025 [Snippet: https://www.alternativeswatch.com/2025/07/01/trend-following-hedge-funds-loss-h1-societe-generale-index/]; +2,39% en 2025 completo [Snippet: https://www.toptradersunplugged.com/?p=20381].
- Capacidad: muy alta. Costo: bajo si se rebalancea semanalmente.

**2 y 5. Momentum y tendencia en cripto.**
- Liu y Tsyvinski (2021), "Risks and Returns of Cryptocurrency", RFS: documenta momentum temporal y efecto atención [CP; working paper: https://www.nber.org/papers/w24877].
- Liu, Tsyvinski y Wu (2022), "Common Risk Factors in Cryptocurrency", JF 77(2). El long-short por quintiles rinde 2,5% a 4,1% **semanal** según ventana [Snippet: https://www.nber.org/papers/w25882]. Lo tomo como bruto; no confirmé el tratamiento de costos.
- Fieberg et al. (2025), "A Trend Factor for the Cross Section of Cryptocurrency Returns" (CTREND), JFQA. Pang y Wang (2026) lo rehacen con el código original: tras la corrección, media 0,05%, Sharpe 0,01 y alfa -1,38% no significativo [Snippet: https://arxiv.org/pdf/2611.01951]. Es la advertencia más fuerte del catálogo: **el alfa dependía de reglas de implementación y universo**.
- Zarattini, Pagani y Barbon (2025), "Catching Crypto Trends": ensamble Donchian long-only con sizing por volatilidad. Reporta Sharpe neto 1,57 en un top-20 rotacional [Snippet: https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf]. Autorreportado.
- "AdaptiveTrend" (2026): Sharpe neto ≈2,4 en 2022-2024 con más de 150 pares [Snippet: https://arxiv.org/pdf/2602.11708]. Autorreportado y con muestra corta: escéptico.
- Costos: con 0,045% taker por lado (tarifa de Hyperliquid citada en §5), una vuelta diaria a 1x consume ≈33% anual; cinco, ≈164% [Cálculo].

**3. Vol targeting.**
- Moreira y Muir (2017), "Volatility-Managed Portfolios", JF, reportó mejoras de Sharpe [CP].
- Cederburg, O'Doherty, Wang y Yan (2020), JFE 138(1): sobre 103 carteras, la versión gestionada gana en 53 y pierde en 50. En tiempo real suele dar menor Sharpe y menor equivalente cierto [Snippet: https://econpapers.repec.org/RePEc:eee:jfinec:v:138:y:2020:i:1:p:95-117].
- Uso correcto: acotar exposición y drawdown.

**4. Carry cripto.**
- Schmeling, Schrimpf y Todorov (2023, rev. 2025), "Crypto Carry", BIS WP 1087. El carry promedia más de 10% anual, con picos mayores a 40%, y lo explican demanda apalancada y capital de arbitraje limitado. Un carry alto anticipa caídas [Snippet: https://www.bis.org/publ/work1087.htm]. Su cash-and-carry con futuros CME a un mes da Sharpe ≈0,59 **antes de costos** [Snippet: https://www.bis.org/publications/working-paper-1087-crypto-carry.pdf].
- He, Manela, Ross y von Wachter, "Fundamentals of Perpetual Futures": Sharpe ≈1,8 en BTC con comisiones minoristas y hasta 3,5 para market makers sin comisión. Los desvíos disminuyen con el tiempo [Snippet: https://arxiv.org/abs/2212.06888].
- **Decaimiento.** "Cryptocurrency as an Investable Asset Class" (2025): Sharpe 6,45 (ago-2020 a may-2025), 4,06 desde 2024 y **negativo en 2025** [Snippet: https://arxiv.org/pdf/2510.14435].
- **Nivel 2026.** Rendimientos de ≈3-5%, cerca o debajo de Treasuries, contra 20-40% a comienzos de 2024 [Snippet, fuente secundaria: https://www.spark.money/glossary/carry-trade]. La actividad de futuros CME tocó mínimos de 14 meses en abril de 2026 por el desarme de la operación [Snippet: https://www.theblock.co/news/business/2026-04-09-cme-bitcoin-futures-activity-slumps-to-14-month-low-as-basis-trade-unwind-drains-institutional-demand-396722].
- **Escala.** USD 500 por pata al 5% rinden ≈USD 25 al año antes de comisiones [Cálculo]. Un Sharpe alto oculta riesgo de contraparte, desanclaje y liquidación de la pata corta.
- Regla propuesta: operar solo si el funding esperado, neto de cuatro ejecuciones, supera T-bills con margen.

**6. Momentum en acciones y crashes.** Daniel y Moskowitz (2016), JFE 122(2). En marzo-mayo de 2009 el decil perdedor subió 163% y el ganador 8%. La versión dinámica duplica aproximadamente alfa y Sharpe [Snippet: https://www.nber.org/papers/w20439]. Quien vende en corto a los perdedores enfrenta ruina en rebotes.

**7. Pares.**
- Gatev, Goetzmann y Rouwenhorst (2006), RFS: hasta 11% anual de exceso; con costos, la versión base queda mayormente no rentable [Snippet de una revisión: https://finance.lab.nycu.edu.tw/Students/105莊凱臣/STATISTICAL-ARBITRAGE-PAIRS-TRADING-STRATEGIES-REVIEW-AND-OUTLOOK.pdf].
- Do y Faff (2012): ≈30 pb mensuales ajustados por riesgo, solo en pares bien emparejados dentro de industrias finas [Snippet: https://strathprints.strath.ac.uk/41722/].
- Rad, Low y Faff (2016): método de distancia, 91 pb mensuales antes de costos y 38 después [Snippet: https://econpapers.repec.org/RePEc:taf:quantf:v:16:y:2016:i:10:p:1541-1558].
- Cripto: Fil y Kristoufek (2020), con 26 monedas en Binance, quedan debajo de benchmarks y muy sensibles a costos [Snippet: https://doaj.org/article/8fbfa5ffeaae44a5a4c635f23f5ca05c]. Un trabajo de 2026 con diez perpetuos halla alfa neto **negativo** a 0,08% ida y vuelta [Snippet: https://www.aimspress.com/aimspress-data/qfe/2026/2/PDF/QFE-10-02-016.pdf].

**8. Intraday momentum.**
- Gao, Han, Li y Zhou (2018), JFE 129(2): la primera media hora predice la última en SPY (1993-2013), R² 1,6% dentro de muestra [Snippet: https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:2:p:394-414]. No encontré un test directo de decaimiento.
- Zarattini, Aziz y Barbon (2024), "Beat the Market": 19,6% anual, Sharpe 1,33 neto, 2007 a principios de 2024 [Snippet: https://ideas.repec.org/p/chf/rpseri/rp2497.html].
- Una implementación en QuantConnect da 9,9% y **Sharpe 0,49** [Snippet: https://www.quantconnect.com/terminal/cache/embedded_backtest_fd22e7bd368af4d6bd31153c9f8c4dad.html]. No es una réplica académica, pero muestra fragilidad.

**9. Reversión.** Avramov, Chordia y Goyal (2006), JF: ganancias menores que los costos probables [Snippet: https://ideas.repec.org/a/bla/jfinan/v61y2006i5p2365-2394.html]. De Groot, Huij y Zhou: 30 a 50 pb semanales netos en grandes capitalizaciones y con ejecución optimizada [Snippet: https://efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2011-Braga/papers/0259_update.pdf]. Eso exige una cartera institucional.

**10 y 11. Volatilidad y 0DTE.**
- Dew-Becker y Giglio (2025), Chicago Fed WP 2025-17: los alfas de opciones son indistinguibles de cero en los últimos 15 años [Snippet: https://www.chicagofed.org/publications/working-papers/2025/2025-17].
- Índice Cboe PUT, 2007 a sep-2025: 6,7% anual, Sharpe 0,49, drawdown -32,7%; S&P 500 TR: 10,7%, 0,60 y -50,9% [Snippet: https://cdn.cboe.com/resources/indices/factsheet/CboeGlobalIndices_PUT-Index.pdf].
- Beckmeyer, Branger y Gayda (2023): los minoristas perdieron más de USD 70 M en 0DTE, de los cuales más de USD 50 M fueron costos [Snippet: https://neudata.co/literature-reviews/zero-day-to-expiry-options-a-losing-bet-for-retail-traders].

**12. PEAD.** Martineau (2022), CFR 11(3-4): inexistente en grandes desde 2006 [Snippet: https://nowpublishers.com/article/Details/CFR-0122]. Dos papers aceptados en 2025 lo contradicen; el diseño muestral explica buena parte de la disputa [Snippet: https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again].

**13. Market making.** Albers, Cucuringu, Howison y Shestopaloff (2025), "The Market Maker's Dilemma", con experimentos reales en el perpetuo BTC de Binance: correlación negativa entre probabilidad de ejecución y retorno posterior. Lo que se ejecuta fácil, pierde [Snippet: https://arxiv.org/abs/2502.18625]. Las órdenes maker sirven para abaratar entradas, no como estrategia.

**14. Arbitraje.** Makarov y Schoar (2020), JFE: desvíos grandes y recurrentes entre 34 exchanges, sobre todo entre países [Snippet: https://eprints.lse.ac.uk/100409]. No encontré medición académica de 2023-2026. El descarte se apoya en estructura (latencia, prefondeo, retiros), no en un dato de decaimiento.

**15. Noticias con LLM.**
- Lopez-Lira y Tang, "Can ChatGPT Forecast Stock Price Movements?": Sharpe máximo 3,28 en la versión de 2024 (3,8 en la de 2023). Explotable solo con costos muy bajos, como los de un market maker [Snippet: https://arxiv.org/pdf/2304.07619v5.pdf]. Los resultados se debilitaron al crecer la adopción de IA [Snippet: https://alphaarchitect.com/chatgpt-forecast-stock-price/].
- **Look-ahead.** Lopez-Lira, Tang y Zhu (2025), "The Memorization Problem": antes del corte de conocimiento no se distingue habilidad de memoria, aunque se le pida al modelo que "olvide" [Snippet: https://arxiv.org/abs/2504.14765]. Gao, Jiang y Yan (2025): la memorización infla sustancialmente la predicción aparente [Snippet: https://arxiv.org/pdf/2512.23847].
- Consecuencia: **todo backtest de una señal LLM anterior al corte del modelo es inválido**. Solo vale el forward test, y una muestra corta posterior al corte también es evidencia débil.

## 3. Resultados reales de minoristas

| Estudio | Hallazgo | Fuente |
|---|---|---|
| Barber, Lee, Liu y Odean (2014), Taiwán 1992-2006 | Menos de 1% gana de forma predecible neto de costos. Top 500: +37,9 pb/día; peores: -28,9 | [Snippet: https://ideas.repec.org/a/eee/finmar/v18y2014icp1-24.html] |
| Chague, De-Losso y Giovannetti, Brasil 2013-2015 | De quienes persistieron más de 300 días, 97% perdió; 1,1% superó el salario mínimo | [Snippet: https://econpapers.repec.org/RePEc:spa:wpaper:2019wpecon47] |
| Barber y Odean (2000), 66.465 hogares | Los más activos: 11,4% anual; mercado: 17,9% | [Snippet: https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/Individual_Investor_Performance_Final.pdf] |
| ESMA (2018), CFD | 74-89% de cuentas pierde; promedio €1.600 a €29.000 | [Snippet: https://www.esma.europa.eu/node/84933] |
| BIS WP 1049 (2022), cripto | 73-81% probablemente perdió. **Es una simulación**, no cuentas observadas | [Snippet: https://www.bis.org/publ/work1049.htm] |

La tasa base para un operador intradía es perder. Automatizar elimina errores emocionales, no costos ni falta de ventaja.

## 4. Overfitting y validación

| Referencia | Aporte | Uso en el sistema |
|---|---|---|
| Bailey y López de Prado (2014), Deflated Sharpe [Snippet: https://papers.ssrn.com/abstract=2460551] | Corrige por selección múltiple y no normalidad | DSR ≥0,95 (umbral propuesto), con **todos** los intentos registrados |
| Bailey et al., PBO/CSCV [Snippet: https://papers.ssrn.com/abstract=2326253] | Probabilidad de que el mejor backtest esté sobreajustado | PBO ≤0,10 (umbral propuesto) |
| Bailey, Borwein, López de Prado y Zhu (2014), Notices AMS [Snippet: https://scholarworks.wmich.edu/math_pubs/40/] | Con 5 años de datos, no más de 45 variantes | Tope de pruebas por hipótesis |
| Harvey, Liu y Zhu (2016), RFS [Snippet: https://www.nber.org/papers/w20592] | Un factor nuevo debe superar t=3 | Vara para señales sin teoría previa |
| White (2000) [Snippet: https://www.econometricsociety.org/publications/econometrica/2000/09/01/reality-check-data-snooping]; Hansen (2005), SPA, DOI 10.1198/073500105000000063 [Snippet] | Bootstrap contra benchmark; SPA refina a White | Comparar la familia completa de variantes |
| McLean y Pontiff (2016), JF 71(1) [Snippet: https://econpapers.repec.org/RePEc:bla:jfinan:v:71:y:2016:i:1:p:5-32] | 97 predictores caen al publicarse. Cifras: 26% fuera de muestra y 58% post publicación [CP] | Descontar ≥50% a todo Sharpe publicado |
| Suhonen, Lennkh y Perez (2017), JPM [Snippet: https://alphaarchitect.com/beware-of-backtest-overfitting/] | 215 estrategias: Sharpe mediano 1,20 en backtest y 0,31 en vivo; deterioro mediano 73%, mayor en las complejas | Favorecer reglas simples |

**Verificación propia** [Cálculo]: con 45 ensayos independientes sin ventaja, el mejor Sharpe esperado sobre 5 años es 1,00; con 1.000 ensayos, 1,46. Un agente que genera cientos de variantes por día fabrica Sharpes de 1,5 a partir de ruido.

**Límite del experimento** [Cálculo]: alcanzar t=2 requiere ≈16 años con Sharpe 0,5 y ≈4 años con Sharpe 1. Unas semanas de paper trading validan la ejecución y los costos, **no el alfa**.

## 5. LLM y agentes operando

| Trabajo | Resultado | Lectura |
|---|---|---|
| FinMem, FinAgent y TradingAgents | Superan a sus baselines en papers propios [Snippet: https://arxiv.org/abs/2412.20138 y https://arxiv.org/pdf/2503.21422] | Ventanas cortas y pocos activos [CP]; expuestos a contaminación |
| FINSABER (KDD 2026) | En 20 años y con universo amplio la ventaja se deteriora: conservadores en alza, agresivos en baja [Snippet: https://arxiv.org/abs/2505.07078] | La refutación más sólida |
| Profit Mirage (2025) | Pasado el corte, casi ningún agente supera un baseline aleatorio [Snippet: https://arxiv.org/abs/2510.07920]. Caída del Sharpe de 51-62% [Snippet secundario: https://www.themoonlight.io/review/profit-mirage-revisiting-information-leakage-in-llm-based-financial-agents] | Fuga de información |
| StockBench (2025) | Mejor modelo ≈+1,9% a +2,5% contra baseline +0,4%. El abstract dice que la mayoría no supera buy-and-hold, pero la sección de resultados sugiere lo contrario [Snippet: https://arxiv.org/pdf/2510.02209 y https://quantex.com.sg/research/2026-10-17-llm-agents-vs-buy-and-hold/] | Inconcluso |
| LiveTradeBench (2025) | 21 LLM, 50 días en vivo: el puntaje LMArena no predice retorno [Snippet: https://arxiv.org/abs/2511.03628] | Mejor modelo no implica mejor trader |
| AI-Trader (2025) | Ningún modelo gana en los tres mercados; en cripto todos perdieron dinero [Snippet secundario: https://quantex.com.sg/research/2026-10-17-llm-agents-vs-buy-and-hold/] | Sin consistencia |
| Alpha Arena S1 (18/10 a 3/11/2025, USD 10.000 por modelo) | Qwen3 Max +22,3%; DeepSeek +4,9%; los otros cuatro perdieron; GPT-5 -62,7% [Snippet: https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/] | nof1 admitió que podía ser suerte |
| Alpha Arena S1.5 | Un solo modelo positivo de ocho (Grok 4.20, ≈+12%) [Snippet: https://aihola.com/article/grok-wins-alpha-arena-trading] | Los ganadores de S1 no repitieron |

**Overtrading.** Gemini hizo 238 operaciones y pagó ≈USD 1.331 en comisiones, 13% de su capital en unas dos semanas y media [Snippet; otras fuentes dan 1.292 o 1.347: https://protos.com/llm-crypto-trading-contest-finds-llms-cant-trade-crypto/]. Según nof1, los costos dominaron el PnL en las primeras corridas. No encontré resultados finales de una temporada 2.

**Veredicto:** hay ganadores aislados en ventanas de semanas; no hay evidencia replicada de alfa neto.

## 6. Kelly, ruina y benchmarks

- MacLean, Thorp y Ziemba (2010), "Good and bad properties of the Kelly criterion", DOI 10.1080/14697688.2010.506108. Kelly maximiza el crecimiento de largo plazo, pero con trayectorias muy volátiles; a 2x Kelly el crecimiento relativo es 0 [Snippet: https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf]. Thorp (2006) es la referencia aplicada [CP].
- En el modelo continuo con parámetros conocidos [Cálculo]:

| Fracción de Kelly | Crecimiento relativo | Prob. de tocar alguna vez la mitad del capital |
|---|---|---|
| 1 | 100% | 50% |
| 1/2 | 75% | 12,5% |
| 1/4 | 44% | 0,8% |

La ventaja real se estima con error y suele sobreestimarse. Por eso propongo un tope de 1/4 de Kelly sobre el Sharpe ya descontado.

**Contraste con 20% semanal** [Cálculo]: 1,2^52 ≈ 13.105x, o **≈+1.310.000% anual**. Aun apostando Kelly completo exige un Sharpe ≈4,4 y una volatilidad anual ≈435%; con medio Kelly, un Sharpe ≈5,0.

| Referencia | Retorno anual | Equivalente semanal | Fuente |
|---|---|---|---|
| Medallion 1988-2018, bruto | 66,1% aritmético; ≈63,3% compuesto | ≈0,95% | [Snippet: https://www.scribd.com/document/470291821/SSRN-id3504766-pdf] |
| Medallion, neto | 39,1% aritmético | n/c | [Snippet: ídem y prensa] |
| Berkshire 1965-2025 | 19,7% compuesto (S&P 500: 10,5%) | ≈0,35% | [Snippet: https://www.nasdaq.com/articles/how-berkshire-hathaway-performed-during-buffetts-final-quarter] |
| Berkshire 1976-2017 | Sharpe 0,79 | n/a | [Snippet: https://gwern.net/doc/economics/2018-frazzini.pdf] |
| SG Trend / Barclay CTA, 2025 | +2,39% / +3,16% provisorio | ≈0,05% | [Snippet: https://www.toptradersunplugged.com/?p=20381 y https://thefullfx.com/ctas-end-2025-on-a-positive-note/] |

El objetivo semanal supera unas 20 veces el ritmo bruto compuesto de Medallion. Debe quedar fuera de la función objetivo: optimizar hacia él empuja a sobreapalancar.

## 7. Recomendación para el diseño

1. **Núcleo:** tendencia long/flat en BTC y ETH, con decisión diaria o semanal, ensamble de pocas ventanas fijadas de antemano, vol targeting y exposición ≤1x al inicio. Short solo si aporta fuera de muestra después de funding.
2. **Satélite condicional:** carry, apagado por defecto y encendido por umbral neto.
3. **Benchmarks obligatorios:** buy-and-hold de BTC con igual volatilidad, señal aleatoria con igual rotación y efectivo.
4. **LLM:** generar hipótesis, revisar código, resumir y alertar. Cualquier señal suya entra solo con forward test sellado.
5. **Costos primero:** se rechaza toda estrategia cuyo retorno bruto esperado no sea ≥3 veces el costo total estimado (umbral propuesto).

## 8. Pendientes

- Leer completos: Crypto Carry, He et al., réplica de CTREND, FINSABER y Catching Crypto Trends (requiere habilitar arxiv.org, bis.org, nber.org y ssrn.com en la red).
- Sharpe agregado de TSMOM y porcentajes de McLean y Pontiff, sin verificar.
- Funding y basis actuales deben medirse con datos del exchange, no con prensa.
