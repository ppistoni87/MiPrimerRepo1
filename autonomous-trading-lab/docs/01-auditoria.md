# Informe de auditoría crítica

Objeto: *Autonomous Trading Lab, diseño conceptual v1.0*. Fecha: 29/12/2026.
Etiquetas: **[Cierto]** calculado o leído acá, **[Probable]** inferencia o fuente vista solo en resumen, **[Suposición]** falta el dato.

## Dictamen

**No pasar a producción. No fondear todavía.** El diseño separa bien la IA de la ejecución y prohíbe los retiros. Pero resuelve la ingeniería de un sistema cuya parte económica no cierra y cuya ventaja no existe todavía. Probé cinco estrategias con reglas escritas antes de ver los datos: ninguna pasó.

Lo que sí vale la pena: usar los USD 1.000 como tope de un experimento de aprendizaje, con un costo fijo cercano a cero hasta que alguna hipótesis pase las puertas de validación.

## Hallazgos por severidad

### Críticos: cualquiera alcanza para frenar

| ID | Hallazgo | Evidencia | Corrección |
|---|---|---|---|
| C1 | **El costo fijo se come el capital.** USD 100 por mes sobre USD 1.000 exige ganar 10% mensual, 214% anual, solo para empatar. Con Claude Max incluido, 20% mensual | [Cierto] Simulación: con Sharpe 1 y 40% de volatilidad, la probabilidad de terminar el año en ganancia cae de 79% a 2% | USD 0 hasta tener una estrategia validada; después, cerca de USD 20 |
| C2 | **No hay ventaja estadística.** El PDF lo admite en su última línea y aun así programa la salida a producción en la semana 4 | [Cierto] 0 de 5 estrategias preregistradas pasan ([informe](04-estrategias-y-simulaciones.md)) | Investigar primero; construir producción solo si algo pasa |
| C3 | **Cuatro semanas no validan nada.** Para rechazar el azar al 95% en ese plazo hace falta un Sharpe de 5,9. Con Sharpe 1 hacen falta 2,7 años | [Cierto] Cálculo | Paper para validar ejecución, no ventaja. Puertas por evidencia, no por calendario |
| C4 | **IBKR no soporta este experimento con USD 1.000.** Sin margen ni ventas en corto de acciones bajo USD 2.000; ningún micro de índice entra de un día para otro; login humano semanal | [Probable] Reglas FINRA 2026 e IBKR, vistas en resumen | Perpetuos en exchange registrado, sujeto a confirmar elegibilidad |
| C5 | **20% semanal como norte empuja a la ruina.** Son 13.105 veces el capital en un año. Exige Sharpe 4,4 apostando Kelly completo, con 435% de volatilidad. Medallion, bruto, rinde cerca de 1% semanal | [Cierto] el cálculo; [Probable] Medallion | Sacarlo de la función objetivo. Maximizar crecimiento con caída acotada |

### Altos

| ID | Hallazgo | Evidencia | Corrección |
|---|---|---|---|
| A1 | **Un LLM que decide compras y ventas choca con los términos de Anthropic.** Los de consumo prohíben apoyarse en el servicio para comprar o vender títulos; la política de uso exige revisión humana calificada de recomendaciones de inversión | [Probable] Textos leídos por un subagente; la interpretación es mía y no es legal | Sin LLM en vivo. **Consultar a Anthropic** si alcanza a cuenta propia y a programar el bot con Max |
| A2 | **Strategy Competition fabrica sobreajuste.** Elegir al mejor entre muchos es lo que infla un backtest: 45 variantes sin ventaja ya dan un Sharpe cercano a 1 en 5 años | [Cierto] Cálculo; [Probable] literatura en [anexo C](anexos/C-estrategias.md) | Preregistro, conteo de ensayos y Sharpe deflactado |
| A3 | **Los cortos en altcoins rompen cualquier volatilidad objetivo.** El 13/7/2023 XRP subió 73% y la estrategia de tendencia perdió 24% en un día con exposición de 1x | [Cierto] Backtest | Tope de 5% por corto en altcoin; stop en el exchange |
| A4 | **Nadie actúa si se cae el servidor.** El diseño nombra un interruptor de emergencia, pero no dice quién lo acciona ni cómo se concilia al volver | [Cierto] PDF, páginas 1 y 2 | Watchdog en otro proveedor, corte en el exchange y conciliación previa a operar |
| A5 | **"Sin deuda adicional" no tiene respaldo contractual.** En IBKR el cliente responde por el déficit. En los exchanges vi declaraciones de ayuda, no cláusulas | [Probable] | Margen aislado, 1x, subcuenta; leer términos antes de fondear |
| A6 | **Las noticias son una vía de ataque.** Datos falsos creíbles engañaron a agentes hasta en 91% de los casos | [Probable] Un paper, visto en resumen | Texto externo fuera del circuito en vivo |
| A7 | **Los límites de riesgo no tienen números.** "Control de apalancamiento" y "límite de pérdida" sin valores no se pueden auditar | [Cierto] PDF, página 2 | [`risk_policy.toml`](../config/risk_policy.toml) |

### Medios

| ID | Hallazgo | Corrección |
|---|---|---|
| M1 | USD 50 de API no alcanzan para agentes cada 1 a 5 minutos: con Sonnet son USD 907 a 8.640 por mes; con Haiku, USD 48 a 432 | Corridas diarias y semanales, cubiertas por los USD 100 de créditos de API que ya trae Max |
| M2 | Fondear por ICBC cuesta entre 8% y 14% del capital; por Takenos, 3% y con dudas sobre el ordenante | USDC, o exchange local si el destino es cripto |
| M3 | La latencia de 500 ms resuelve un problema inexistente: la prueba intradía perdió por comisiones, no por lentitud | Bajar la frecuencia |
| M4 | LangGraph, Redis, PostgreSQL, Rust y React suman fallas posibles sin sumar retorno | systemd, SQLite, Python, Telegram |
| M5 | El diseño no menciona impuestos. Los perpetuos podrían tributar hasta 35% y sus pérdidas no compensan otras rentas | Contador y exportación desde el día uno |
| M6 | No hay política de dependencias. En enero de 2026 los clientes oficiales de dYdX se publicaron con código malicioso | Versiones con hash y 14 días de espera |

### Lo que estaba bien

Separar inteligencia de ejecución, prohibir retiros por API, impedir que el sistema cambie sus límites, incluir un revisor adversarial y advertir que no hay ventaja probada. Todo eso se conserva.

## Viabilidad económica

![Probabilidad de ganar según costo fijo](../results/costo_fijo.png)

| Costo fijo | Con USD 1.000 | Con USD 5.000 | Con USD 25.000 |
|---|---|---|---|
| USD 10/mes | 12,7% anual para empatar | 2,4% | 0,5% |
| USD 25/mes | 34,5% | 6,2% | 1,2% |
| USD 100/mes | **214%** | 26,8% | 4,9% |

La estrategia menos mala del estudio, con su retorno medio recortado a la mitad, deja una mediana de **USD 50 por año** sobre USD 1.000. Un servidor de USD 12 cuesta USD 144. **A esta escala el sistema pierde plata aun si funciona.** Lo que se compra es aprendizaje e infraestructura, y así conviene presupuestarlo.

## Una trampa para tener presente

Con 80% de volatilidad y **ninguna ventaja**, la probabilidad de tener al menos una semana de +20% en el año es 82%. Con ventaja negativa (Sharpe -1), 75%. El sistema te va a mostrar una semana espectacular aunque esté roto. **Una semana de +20% no es evidencia de nada**, y es el momento de mayor riesgo de subir capital.
