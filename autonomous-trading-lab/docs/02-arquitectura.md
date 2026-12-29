# Arquitectura

## Decisión central

La autonomía vive en un motor determinístico. Los agentes de IA trabajan antes (investigar, programar) y después (auditar), nunca en el camino de una orden. Hay tres motivos:

1. **No hay evidencia replicada de alfa neto en agentes LLM** ([anexo C](anexos/C-estrategias.md), sección 5). En Alpha Arena perdieron 4 de 6 modelos en la primera temporada y 7 de 8 en la siguiente.
2. **Los términos de Anthropic.** Los de consumo, que rigen Max, prohíben apoyarse en el servicio para comprar o vender títulos y también para recibir asesoramiento sobre títulos o derivados. Eso podría alcanzar al investigador, no solo a un LLM en vivo. La política de uso pide que una persona calificada, con formación o experiencia, revise las recomendaciones de inversión antes de ejecutarlas ([anexo D](anexos/D-tecnologia.md), sección 1).
3. **Seguridad.** En simulaciones publicadas, un tablero de indicadores falso engañó a agentes hasta en 91% de los casos, el peor escenario; la inyección de instrucciones promedió 14%. Un modelo sin claves no puede enviar órdenes, aunque sí escribir una mala estrategia: por eso hay revisión adversarial y firma humana.

## Planos y límites de confianza

```mermaid
flowchart LR
  subgraph L["LABORATORIO · Claude Code · sin claves"]
    INV[Investigador] --> REV[Revisor adversarial]
    ING[Ingeniero del motor] --> REV
  end
  REV --> PR[Pull request]
  PR --> H{{Persona firma<br/>estrategia y límites}}
  H -->|artefacto + hash| M
  subgraph P["PRODUCCIÓN · VPS · determinístico, sin LLM"]
    M[Señal] --> G[Gate de riesgo] --> X[Ejecutor] 
    C[Conciliador] --> G
    X --> B[(Libro SQLite<br/>encadenado por hash)]
    C --> B
  end
  X <-->|clave solo trading, IP fija| E[(Exchange<br/>subcuenta aislada)]
  E --> C
  E --> D[Datos] --> M
  B -->|copia de solo lectura| A[Auditor operativo]
  A -->|solo pedir_pausa| S[Máquina de estados]
  S --> G
  A --> T[Reporte por Telegram]
  subgraph W["WATCHDOG · otro proveedor"]
    K[Latido y kill switch]
  end
  M <-.latido y acuse.-> K
  K -->|cancelar y cerrar| E
```

Una flecha que no existe es un control: nada del laboratorio llega al exchange, y el auditor no puede aumentar riesgo.

## Vida de una orden

```mermaid
flowchart TD
  A[Cierre de vela] --> B{¿Datos frescos y<br/>reloj sincronizado?}
  B -- no --> Z[No operar y alertar]
  B -- sí --> C[Posición objetivo]
  C --> D{¿Libro y exchange<br/>coinciden?}
  D -- no --> Y[Pausar, conciliar]
  D -- sí --> E{Gate: exposición, pérdida,<br/>tamaño, precio, frecuencia}
  E -- rechaza --> R[Registrar motivo]
  E -- reduce o aprueba --> F[Guardar intención con ID único]
  F --> G[Enviar orden límite]
  G --> H{¿Acuse?}
  H -- timeout --> I[Consultar por ID,<br/>nunca reenviar a ciegas]
  H -- sí --> J[Stop residente en el exchange]
  J --> K[Conciliar y registrar costo real]
```

## Cortes de riesgo

```mermaid
stateDiagram-v2
  state "Operando" as O {
    [*] --> Activo
    Activo --> Reducido: caída 12%
    Reducido --> Activo: nuevo máximo
  }
  [*] --> Detenido
  Detenido --> O: persona arma
  O --> Pausa: pérdida diaria 3% o semanal 7%
  O --> Pausa: pedir_pausa del auditor
  Pausa --> O: 00:00 UTC o lunes
  Pausa --> Detenido: pausa del auditor, revisa una persona
  O --> Muerto: caída 25%, capital 600, conciliación rota, firma inválida
  O --> Muerto: /halt, sin watchdog 120 s, cierre externo, 7 días sin persona
  Pausa --> Muerto: mismas causas
  Muerto --> Detenido: persona, con informe escrito
```

Toda entrada a Pausa o Muerto ejecuta `emergency_close()`. Rearmar desde Muerto reinicia el máximo de referencia y consume uno de dos rearmados permitidos. El piso de USD 600 no se reinicia: termina el experimento.

Los umbrales están en [`config/risk_policy.toml`](../config/risk_policy.toml). La pérdida total es una capacidad que el inversor acepta, no un plan: una caída de 25% con 20% de volatilidad objetivo ya indica que la hipótesis o el motor fallaron, y seguir solo compra más daño.

## Qué pasa con los 10 agentes originales

| Original | Destino | Motivo |
|---|---|---|
| Orquestador (LangGraph) | **Eliminado** | systemd y una máquina de estados alcanzan. El LLM no gobierna el flujo |
| 01 Market Intelligence | **Eliminado** del ciclo en vivo | Texto externo sin ventaja demostrada y con riesgo de manipulación |
| 02 Regime Detection | **Código** | Es volatilidad y tendencia: una fórmula, no un agente |
| 03 Opportunity Scanner | **Código** | Es un ranking por volumen |
| 04 Quantitative Research | **Agente** `investigador` | Tarea abierta: acá un LLM aporta |
| 05 Strategy Competition | **Código + proceso** | Una competencia que elige al ganador es la receta del sobreajuste. La reemplazan preregistro y Sharpe deflactado |
| 06 Capital Allocation | **Código** | Volatilidad objetivo |
| 07 Risk Guardian | **Código**, proceso crítico | Un control de riesgo no puede ser probabilístico |
| 08 Adversarial Agent | **Agente** `revisor-adversarial` | Contexto limpio, sin las conclusiones del autor |
| 09 Execution Agent | **Código** | Idempotencia y latencia |
| 10 Performance Agent | **Agente** `auditor-operativo` + métricas por código | Una corrida diaria |
| (faltaba) | **Agente** `ingeniero-motor` | Construye por tareas con tests |
| (faltaba) | **Watchdog externo** y **conciliador** | El diseño original no dice quién actúa si se cae el VPS |

De 10 agentes permanentes quedan 4 a demanda.

## Matriz de agentes, skills, herramientas y permisos

| Actor | Tipo | Modelo y frecuencia | Skills | Herramientas | Puede | No puede |
|---|---|---|---|---|---|---|
| `investigador` | LLM | Opus, por hipótesis | `atl-preregistro`, `atl-validacion` | Lectura, Bash, Write, web | Preregistrar, correr backtests | Leer la reserva, tocar riesgo, ver claves |
| `revisor-adversarial` | LLM | Opus, por entrega | `atl-validacion` | Lectura, Bash | Rechazar | Editar, aprobar solo |
| `ingeniero-motor` | LLM | Sonnet, por tarea | – | Edición, Bash | Abrir pull requests | Fusionar, desplegar, editar la política |
| `auditor-operativo` | LLM | Haiku, diario | `atl-auditoria-operativa` | Solo Read, sobre un informe que genera el código | Pedir pausa | Ejecutar comandos, ver el exchange |
| Motor (señal, gate, ejecutor, conciliador) | Código | Continuo | – | API de trading | Operar dentro de la política | Retirar, transferir, cambiar límites |
| Watchdog | Código | Continuo, otro proveedor | – | API de trading, segunda clave | Cancelar, cerrar, atender `/halt` | Retirar. No abrir posiciones es una regla de su código: el exchange no ofrece ese permiso |
| Persona | Humano | 15 min por semana | – | Todo | Firmar, fondear, retirar, rearmar | – |

**Paralelización.** Solo en investigación: hipótesis independientes o búsquedas de lectura. Las escrituras van en un hilo. Anthropic midió 15 veces más tokens en multiagente que en un chat, y solo conviene cuando las tareas no comparten contexto.

**Memoria.** Archivos versionados en git: preregistros, `research/ensayos.csv` y decisiones. Sin base vectorial: el volumen no la justifica y git deja rastro.

**Aprendizaje.** El sistema no se reentrena ni ajusta parámetros en vivo. Aprende por ciclo mensual: lo observado genera una hipótesis nueva, que pasa por todas las puertas. Autoajustar sobre pérdidas recientes es sobreajuste automatizado.

**Refuerzos en Claude Code.** `.claude/settings.json` niega la política, la reserva y los secretos, y un hook falla cerrado. Es segunda capa: la propia documentación aclara que `deny` y el sandbox no son barreras de seguridad. La barrera es que las claves no existen en ese equipo.

## Tecnología

| Original | Propuesta | Motivo |
|---|---|---|
| Rust | Python | Señal y firma: p99 0,12 ms medido. Con velas diarias, la red y la frecuencia mandan |
| Objetivo < 500 ms | Sin objetivo de latencia para la señal; < 2 s hasta acuse, < 10 s en el kill switch | La estrategia decide una vez por día o semana. Medio segundo no cambia el resultado |
| LangGraph | systemd | Menos piezas |
| Redis + PostgreSQL | SQLite WAL + Parquet/DuckDB | Un solo escritor |
| VectorBT | Backtester propio, y NautilusTrader 1.231.0 para paridad con producción | Mismo código en prueba y en vivo. Fijar versión: migra a 2.0 |
| React o Next.js | Telegram + reporte diario | Un panel no reduce riesgo ni genera retorno |
| IA cada 1 a 5 minutos | Una corrida diaria, una semanal, eventos | De USD 907 a 17.280 por mes con Sonnet u Opus a menos de USD 50 |
