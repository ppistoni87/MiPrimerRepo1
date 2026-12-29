> Investigación de un subagente, sin editar. El presupuesto final está en docs/05-presupuesto-y-roadmap.md.

# Capa agéntica y tecnológica: hallazgos verificados al 2026-12-29

**Etiquetas.** [Leído]: abrí la fuente. [Snippet]: solo vi el resumen del buscador; el sitio estaba bloqueado o no lo abrí. [Medido]: lo ejecuté acá. [Inferencia]: juicio propio. [No verificado]: sin fuente.

## 0. Conclusiones que cambian el diseño

1. **El plan Max ya trae USD 100/mes de créditos de API.** Cubren Messages API, Batch, Managed Agents y Agent SDK, y no se acumulan. El LLM operativo puede costar USD 0 adicionales.
2. **Un LLM que decida operaciones reales sin revisión humana choca con las políticas de Anthropic.** La autonomía tiene que estar en el motor determinístico, no en Claude.
3. **Los 10 agentes cada 1 a 5 minutos cuestan entre USD 907 y USD 17.280/mes con Sonnet u Opus.** Con Haiku 5.5 bajan a USD 48-432. El costo ya no alcanza para descartarlos; sí la falta de ventaja demostrada y el punto 2.
4. **Hetzner dejó de ser la opción obvia.** Subió precios dos veces en 2026 y no confirmé que opere en Tokio.
5. **Redis, Postgres, LangGraph y Rust propio no hacen falta** a esta escala.

## 1. Claude Max USD 100 y automatización

| Tema | Estado vigente | Fuente |
|---|---|---|
| Precio y uso | USD 100/mes en la web; 5x el uso de Pro cada 5 horas y cada semana; límite semanal global y otro separado para Fable; "We don't guarantee uninterrupted service" | [Max plan](https://support.claude.com/en/articles/11049741-what-is-the-max-plan) [Leído] |
| `claude -p` y Agent SDK con login del plan | Siguen consumiendo los límites de la suscripción. El cambio anunciado para junio quedó en pausa el 15-jun-2026 | [Agent SDK con tu plan](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan) [Leído] |
| Créditos de API | Max: USD 100/mes. Se reclaman a los 7 días de plan, vinculando una organización de Console. Vencen cada ciclo. Al agotarse, las llamadas se detienen salvo que haya créditos comprados o auto-reload | [Monthly API credits](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans) [Leído] |
| Qué no cubren | Claude Code interactivo, GitHub Action de Claude Code, extensiones de IDE, Bedrock, Vertex y Foundry | Ídem [Leído] |
| `claude -p` con créditos | Sí, si corre con una API key de la organización vinculada | Ídem [Leído] |
| GitHub Actions con suscripción | Permitido con `CLAUDE_CODE_OAUTH_TOKEN`, generado con `claude setup-token` (dura un año) | [GitHub Actions](https://code.claude.com/docs/en/github-actions), [Authentication](https://code.claude.com/docs/en/authentication) [Leído] |
| Tareas programadas en la nube (ex rutinas) | Incluidas en Max, en research preview; consumen el plan; tope de 100 corridas programadas por hora y cuenta | [Routines](https://code.claude.com/docs/en/routines) [Leído] |

**¿Suscripción o API key para un proceso 24/7?** La documentación habilita scripts y CI propios con la suscripción, pero con límites:

- Los límites publicitados "assume ordinary, individual usage of Claude Code and the Agent SDK". Quien construye productos o servicios "should use API key authentication". [Legal and compliance](https://code.claude.com/docs/en/legal-and-compliance) [Leído]
- Los términos de consumo prohíben el acceso "through automated or non-human means, whether through a bot, script, or otherwise", salvo con API key o permiso explícito. [Consumer Terms](https://www.anthropic.com/legal/consumer-terms) [Leído]

**Recomendación [Inferencia]:** suscripción para desarrollar; API key con los créditos incluidos para todo proceso desatendido. Dejar auto-reload apagado convierte el crédito en un tope duro de gasto.

### Restricción financiera (hallazgo crítico)

- **Términos de consumo (rigen Max).** Prohíben "To rely upon the Services, the Materials, or the Actions to buy or sell securities or to provide or receive advice about securities, commodities, derivatives, or other financial products or services". [Consumer Terms](https://www.anthropic.com/legal/consumer-terms) [Leído]
- **Términos comerciales (rigen la API).** No encontré una cláusula equivalente. Sigue aplicando la Usage Policy. [Commercial Terms](https://www.anthropic.com/legal/commercial-terms) [Leído, por búsqueda de términos]
- **Usage Policy.** Es de alto riesgo "a personalized recommendation to buy, sell, hold, or allocate among specific investment products, such as securities, funds, digital assets". Exige que una persona calificada la revise "before it is used to implement a decision" e informar que intervino IA. [Usage Policy](https://www.anthropic.com/legal/aup) [Leído]
- **Exclusiones útiles.** Investigación y análisis internos que no sean la recomendación final, y "Carrying out a decision a person has already made, or applying a fixed rule, formula, or algorithm where the model exercises no judgment about the individual". [Leído]
- **Vigencia.** El [anuncio](https://www.anthropic.com/news/2026-usage-policy-update) dice 12 de noviembre; la página de la política dice 8 de diciembre de 2026. Ambas fechas ya pasaron. [Leído]

**Diseño compatible [Inferencia, no es asesoramiento legal]:** Claude investiga, escribe código y redacta informes. Una persona aprueba cada estrategia y sus límites. El motor determinístico ejecuta esas reglas solo, sin LLM en el camino de la orden. Un LLM que emita compra/venta en vivo sin revisión previa no cumpliría, según mi lectura. Dos dudas para consultar a Anthropic: si alcanza a la cuenta propia de una persona, y si usar Max para programar el bot ya cuenta como "rely upon".

## 2. Costos de API

Precios en USD por millón de tokens. [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) [Leído]

| Modelo | Entrada | Salida | Lectura de caché | Escritura 5 min / 1 h | Batch (entrada/salida) |
|---|---|---|---|---|---|
| Opus 5.6 | 4 | 20 | 0,20 | 5 / 8 | 2 / 10 |
| Sonnet 5.6 | 2 | 10 | 0,10 | 2,50 / 4 | 1 / 5 |
| Haiku 5.5 (hasta 100k de entrada) | 0,10 | 0,50 | 0,01 | 0,125 / 0,20 | 0,05 / 0,25 |

La búsqueda web cuesta USD 10 cada 1.000. El caché exige un mínimo de 512 tokens en estos tres modelos. [Leído]

### Diseño original: 10 agentes, 24/7, 30 días, 6.000 tokens de entrada y 800 de salida

| Modelo | Cada 1 min, sin caché | Cada 1 min, con caché | Cada 5 min, sin caché | Cada 5 min, con caché |
|---|---|---|---|---|
| Opus 5.6 | 17.280 | 9.072 | 3.456 | 1.815 |
| Sonnet 5.6 | 8.640 | 4.536 | 1.728 | 907 |
| Haiku 5.5 | 432 | 238 | 86 | 48 |

Son 432.000 y 86.400 llamadas por mes. Verificado con `sim/costos_llm.py`.

- **El caché es el caso ideal:** 5.000 de los 6.000 tokens son fijos, TTL de 1 hora y ningún fallo.
- **La salida está subestimada.** El razonamiento se cobra como salida y no se puede apagar en Opus 5.6 ni Sonnet 5.6. Con 3.000 tokens de salida, Opus cada minuto llega a USD 36.288 y Haiku cada 5 minutos a USD 181.
- **Batch no sirve para este ciclo**, porque es asincrónico.

### Diseño alternativo: 1 corrida diaria, 1 semanal y 20 eventos por mes

Supuestos propios, en tokens acumulados de entrada/salida: diaria 150k/10k, semanal 600k/40k, evento 30k/3k. Incluye 430 búsquedas (USD 4,30).

| Modelo | Total/mes | Con el triple de consumo |
|---|---|---|
| Opus 5.6 | 45,76 | 137,27 |
| Sonnet 5.6 | 25,03 | 75,08 |
| Haiku 5.5 | 5,34 | 16,01 |

Opus entra en el crédito de USD 100 con margen de 2x, no de 3x. Batch baja a la mitad los tokens si la corrida se arma como pedidos independientes.

## 3. Agentes de Claude Code

| Mecanismo | Sirve para | Límite real | Fuente |
|---|---|---|---|
| Subagentes | Separar investigación y revisión con `tools`, `disallowedTools` y `maxTurns` | Si la sesión principal está en `bypassPermissions`, `acceptEdits` o `auto`, se ignora el `permissionMode` del subagente | [Sub-agents](https://code.claude.com/docs/en/sub-agents) [Leído] |
| Reglas `deny` | Se evalúan primero y ganan sobre `allow` | `Bash(curl *)` no frena `/usr/bin/curl` ni `sh -c`; la documentación dice que no es una barrera de seguridad | [Permissions](https://code.claude.com/docs/en/permissions) [Leído] |
| Hook `PreToolUse` | Bloquear con `permissionDecision: "deny"` o exit 2 | Exit 1 normalmente no bloquea, y un hook que vence por tiempo **deja pasar la llamada** salvo que se configure `onFailure` | [Hooks](https://code.claude.com/docs/en/hooks) [Leído] |
| `claude -p --bare` | Arranque rápido y predecible en scripts | **Los hooks no corren**; exige API key. Sin `--bare`, `-p` ejecuta hooks y MCP del proyecto sin pedir confianza | [Headless](https://code.claude.com/docs/en/headless) [Leído] |
| Sandbox de Bash | Contener errores | "Bash sandboxing isn't a security boundary"; hooks y MCP locales corren afuera | [Sandboxing](https://code.claude.com/docs/en/sandboxing) [Leído] |
| Skills | Procedimientos repetibles (backtest, reporte) | Son instrucciones, no controles | [Inferencia] |
| MCP | Datos de solo lectura | Un MCP con permiso de trading expone la cuenta al modelo | [Inferencia] |

**Regla de diseño [Inferencia]:** la barrera es la ausencia de credenciales. Claude corre en otro contenedor o máquina, sin claves de exchange ni ruta de red al ejecutor. Entrega cambios por pull request. Hooks y `deny` son la segunda capa.

**¿Cuándo aporta el multiagente?**

- **A favor:** en investigación amplia y paralela, Anthropic midió 90,2% de mejora sobre un agente solo en su evaluación interna. [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system) [Leído]
- **En contra:** usa unas 15x los tokens de un chat (un agente, unas 4x). No conviene si los agentes comparten contexto o dependen mucho entre sí. [Ídem, Leído]
- **Fallas:** Cemri et al. identifican 14 modos en tres grupos: diseño del sistema, desalineación entre agentes y verificación. [arXiv 2503.13657](https://arxiv.org/abs/2503.13657) [Snippet]
- **Cognition:** pasó de "Don't Build Multi-Agents" (jun-2025) a aceptar varios agentes que aportan inteligencia mientras las escrituras siguen en un solo hilo (abr-2026). [Cognition](https://cognition.com/blog/multi-agents-working) [Snippet]

**Aplicación:** un agente de investigación, subagentes de lectura cuando haya búsqueda paralela y un revisor adversarial con contexto limpio. Diez roles permanentes no se justifican.

## 4. Stack

| Decisión | Elección | Motivo |
|---|---|---|
| Orquestación | systemd timers + máquina de estados | LangGraph se define como orquestación de bajo nivel para agentes de larga duración con estado ([docs](https://docs.langchain.com/oss/python/langgraph/overview) [Snippet]). Acá el LLM corre por lotes y no gobierna el flujo [Inferencia] |
| Lenguaje | Python | Parseo, señal y firma: p50 0,03 ms, p99 0,12 ms [Medido, microbenchmark sin red]. En 100-500 ms domina la red |
| Estado y órdenes | SQLite WAL | Commit durable: p50 0,09 ms, p99 0,81 ms [Medido acá; medir en el VPS]. Un solo escritor alcanza |
| Investigación | DuckDB + Parquet | Un proceso escribe, o varios solo leen ([docs](https://duckdb.org/docs/lts/connect/concurrency.html) [Snippet]) |
| Redis | No | En NautilusTrader es "optional" ([README](https://github.com/nautechsystems/nautilus_trader) [Leído]) |
| Postgres | No por ahora | Reconsiderar con varias máquinas o escritores [Inferencia] |

### Frameworks (GitHub y PyPI, 2026-12-29) [Leído]

| Proyecto | Última versión estable | Último commit | Licencia | Conectores pedidos |
|---|---|---|---|---|
| NautilusTrader | 1.231.0 (2-ago-2026); 2.0.0rc12 (26-dic) | 29-dic | LGPL-3.0+ | IBKR, Binance, Bybit, OKX, Hyperliquid y Deribit, todos "stable" |
| freqtrade | 2026.11 (30-nov) | 29-dic | GPL-3.0 | Binance, Bybit, OKX, Hyperliquid (spot y futuros). Sin IBKR ni Deribit en su README |
| hummingbot | 20261118 (18-nov) | 18-nov | Apache-2.0 | Binance, Bybit, OKX, Hyperliquid. Sin IBKR ni Deribit en su README |
| vectorbt | 1.2.3 (24-dic) | 28-dic | Apache-2.0 + Commons Clause (no permite vender el software) | Solo investigación |
| ib_async | 3.1.0 (7-dic) | 28-dic | BSD-2 | IBKR |
| ccxt | 4.6.0 (29-dic) | no revisado | MIT | Multi-exchange; conectores no revisados |
| backtrader | 1.9.78.123 (abr-2023) | no revisado | GPLv3+ | Sin versiones nuevas desde 2023: evitar |

**Elección [Inferencia]:** NautilusTrader si se requiere IBKR o Deribit, o el mismo código en backtest y vivo; freqtrade si el alcance es solo cripto direccional. Nautilus está migrando a 2.0 y desaconseja las versiones candidatas con capital real. Conviene fijar 1.231.0 y presupuestar la migración, porque la API de Python cambia.

## 5. Hosting y operación

| Proveedor | Precio mensual | Etiqueta |
|---|---|---|
| Lightsail 2 GB / 2 vCPU / 60 GB / 3 TB | USD 12 (1 GB: USD 7). Hay región Tokio y Londres; **no confirmé que Tokio cueste lo mismo** | [Snippet, AWS](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-bundles.html) |
| DigitalOcean 2 GB / 1 vCPU | USD 12 (1 GB: USD 6); backup semanal +20% | [Snippet, DO](https://www.digitalocean.com/pricing/droplets) |
| Hostinger KVM 1 / KVM 2 | USD 6,49 / 8,99 a 24 meses; renueva a 11,99 / 14,99 | [Snippet, Hostinger](https://www.hostinger.com/vps-hosting) |
| Hetzner CX23 / CAX11 (Alemania, Finlandia) | EUR 5,49 / 5,99 sin IVA ni IPv4, para altas desde el 15-jun-2026. Un tercero reportó en octubre que no se podían contratar | [Snippet, terceros](https://www.bitdoze.com/hetzner-cloud-cost-optimized-plans/) |

freqtrade recomienda 2 GB de RAM y 2 vCPU como mínimo. [README](https://github.com/freqtrade/freqtrade) [Leído]

**Ubicación**

| Exchange | Dónde | Evidencia |
|---|---|---|
| Hyperliquid | AWS Tokio: unos 3 ms desde Tokio, 169 desde Ashburn, 243 desde Fráncfort | [Snippet, prensa sobre Glassnode](https://invezz.com/in/news/2026/03/30/hyperliquid-traders-in-tokyo-gain-200ms-edge-over-global-rivals/) |
| Binance | AWS Tokio para WS API y FIX | [Snippet, Glassnode](https://latency.glassnode.com/cex/about) |
| Deribit | Equinix LD4, Slough (Londres) | [Snippet, Deribit](https://support.deribit.com/hc/en-us/articles/25944617582877) |
| Bybit y OKX | Ubicación no confirmada; medir antes de contratar | [No verificado] |

**Geobloqueo.** Evitar servidores en EE. UU.: Bybit devuelve 403 a IP de EE. UU. y China continental ([docs](https://bybit-exchange.github.io/docs/v5/guide) [Snippet]) y Binance devuelve 451 ([foro](https://dev.binance.vision/t/error-451-when-accessing-the-futures-api-from-us/16725) [Snippet]). Hay reportes de bloqueo a rangos de datacenter fuera de EE. UU. Probar una llamada autenticada antes de pagar más de un mes. El servidor no habilita a operar: manda la residencia del titular, y usarlo para eludir una restricción arriesga la cuenta.

**Monitoreo gratuito**

- Healthchecks.io: 20 tareas. [Pricing](https://healthchecks.io/pricing) [Snippet]
- Grafana Cloud Free: 10.000 series activas, 50 GB de logs, 14 días. [Pricing](https://grafana.com/pricing/) [Leído]
- Bot de Telegram para alertas y `/halt`: costo cero [No verificado].

El dead-man switch tiene que vivir fuera del VPS. Conviene sumar órdenes de protección residentes en el exchange. [Inferencia]

**Presupuesto mensual adicional [Inferencia sobre los precios anteriores]**

| Concepto | USD |
|---|---|
| VPS de 2 GB | 12 |
| Snapshots y copia externa cifrada (reserva) | 5 |
| Monitoreo | 0 |
| API de Claude, cubierta por créditos | 0 |
| Contingencia | 15 |
| **Total** | **32** |

Sin los créditos se suman entre USD 25 y 46, y el total queda en USD 57-78. Aun así, USD 32/mes son 3,2% mensual sobre USD 1.000 antes de ganar nada; con Max son USD 132, un 13,2%. El tope de USD 100 adicionales equivaldría a 10% mensual.

## 6. Seguridad

**Manipulación por noticias**

- En unas 10.000 decisiones simuladas, la inyección de instrucciones logró 14% de éxito promedio, pero un panel de indicadores falso llegó a 91% contra un agente a punto de mantener. [arXiv 2610.26438](https://arxiv.org/pdf/2610.26438) [Snippet]
- Titulares alterados con caracteres similares o texto oculto redujeron 17,7 puntos el retorno anual con un ataque de un solo día. [arXiv 2601.13082](https://arxiv.org/abs/2601.13082) [Snippet]
- **Implicancia:** filtrar "ignorá tus instrucciones" no alcanza. El peligro principal son datos falsos creíbles.

**Incidentes reales**

- **3Commas (dic-2022):** se filtraron claves API de usuarios, unas 100.000 según varios medios. El CEO confirmó que eran auténticas. Las pérdidas citadas, cerca de USD 22 millones, no están auditadas. [Cointelegraph](https://cointelegraph.com/news/3commas-ceo-confirms-api-key-leak-following-warning-from-cz) [Snippet]
- **dYdX (ene-2026):** versiones maliciosas de los clientes oficiales. PyPI `dydx-v4-client` 1.1.5post1 sumaba un troyano; npm `@dydxprotocol/v4-client-js` 3.4.1, 1.22.1, 1.15.2 y 1.0.31. [Socket](https://socket.dev/blog/malicious-dydx-packages-published-to-npm-and-pypi) [Snippet]
- **Bots falsos:** más de 50 paquetes maliciosos en más de 100 repositorios de bots para Polymarket, Hyperliquid y otros. [Panther](https://panther.com/blog/mapping-the-contagious-trader-delivery-network) [Snippet]
- **TrapDoor (may-2026):** campaña en npm, PyPI y Crates.io que además inyecta instrucciones a asistentes de código. [Cointelegraph](https://cointelegraph.com/news/coordinated-crypto-stealer-campaign-trapdoor-detected-targeting-developers) [Snippet]

**Controles mínimos [Inferencia]**

| Riesgo | Control |
|---|---|
| Robo de clave | Clave sin retiro, atada a IP fija, en subcuenta con solo el capital del experimento; rotación trimestral |
| Clave robada que opera sin retirar | Límites de tamaño y apalancamiento en el exchange cuando existan; lista de instrumentos líquidos; alerta por orden no reconocida |
| Paquete malicioso | Versiones con hash (`uv.lock`, `--require-hashes`), espera de 7 a 14 días antes de actualizar, CI sin secretos, nada de bots clonados |
| Noticias falsas | El LLM no tiene claves y devuelve un esquema cerrado; el texto externo solo puede reducir riesgo, nunca abrir ni ampliar posiciones |
| Asistente de código comprometido | Entorno separado del ejecutor, revisión humana del diff y despliegue firmado |
| Caída del VPS | Órdenes de protección en el exchange, dead-man switch externo y reconciliación al reiniciar |

## 7. Pendientes

- Interpretación de Anthropic sobre cuenta propia y uso de Max para programar el bot.
- Precio de Lightsail en Tokio; ubicación de Bybit y OKX.
- Elegibilidad de Argentina en cada exchange, fuera del alcance de este informe. Claude sí está disponible en Argentina. [Regiones](https://www.anthropic.com/supported-countries) [Leído]
- Sitios bloqueados en esta sesión: arXiv, AWS, DigitalOcean, Hetzner, Hostinger, Healthchecks.io, Cognition y Deribit. Todo lo atribuido a ellos es [Snippet].
