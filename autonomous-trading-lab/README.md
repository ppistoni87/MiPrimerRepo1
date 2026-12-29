# Autonomous Trading Lab

Auditoría y rediseño del diseño conceptual v1.0. Estado: **investigación. Sin operaciones reales, sin claves, sin capital.**

**Dictamen:** no fondear todavía. Ocho estrategias probadas con reglas escritas de antemano, ninguna pasó. La que menos pierde es tendencia en BTC y ETH al contado, sin deuda y casi sin costo. Con USD 1.000, un costo de USD 100 mensuales exige 214% anual para empatar.

| Leer | Para |
|---|---|
| [01 Auditoría](docs/01-auditoria.md) | Hallazgos por severidad y viabilidad económica |
| [02 Arquitectura](docs/02-arquitectura.md) | Diagramas, de 10 agentes a 4, matriz de permisos |
| [03 Brokers y fondeo](docs/03-brokers-y-fondeo.md) | Comparativa desde Argentina y qué confirmar a mano |
| [04 Estrategias y simulaciones](docs/04-estrategias-y-simulaciones.md) | Backtests, Monte Carlo y ruina |
| [05 Presupuesto y roadmap](docs/05-presupuesto-y-roadmap.md) | Costos, épicas, tareas y regla de cierre |
| [07 Menor pérdida](docs/07-menor-perdida.md) | **Lo último**: tres hipótesis más, ninguna pasa, y la chance real de 10% semanal |
| [06 Especificación](docs/06-especificacion.md) | Cómo construirlo con Claude Code |

`sim/` código del estudio · `results/` salidas · `config/` política de riesgo · `.claude/` agentes, skills y hook · `docs/anexos/` investigación con fuentes

No es asesoramiento financiero, legal ni impositivo.
