> Investigación de un subagente, sin editar. La recomendación final está en docs/03-brokers-y-fondeo.md. Este anexo mira solo brokers tradicionales y por eso recomienda IBKR.

# Brokers regulados para trading algorítmico con USD 1.000 (persona física, residente fiscal argentino)

Consulta: 2026-12-29. Solo lectura; no se abrieron cuentas ni se completaron formularios.

**Calidad de la evidencia.** El proxy bloqueó el acceso directo a los sitios probados (finra.org, IBKR, IOL, Alpaca, CME, entre otros). **No hay ninguna fuente [Leído].** Todo es:
- **[Snippet]**: visto en resultados de búsqueda, no en la página completa. "s/f" = sin fecha visible. "3º" = fuente de terceros, no oficial.
- **[No verificado]**: sin fuente suficiente, o conocimiento general.
- **[Cálculo]**: aritmética propia sobre datos citados.

Antes de fondear hay que abrir a mano las páginas marcadas en la sección 6.

## 1. Regla PDT: ya no exige USD 25.000, pero quedan USD 2.000

| Punto | Estado | Fuente |
|---|---|---|
| Aprobación SEC | 14-abr-2026, Release 34-105226, SR-FINRA-2025-017 | [Snippet] [WilmerHale, 23-abr-2026](https://www.wilmerhale.com/en/insights/client-alerts/20260423-sec-approves-amendments-to-finra-rule-4210-replacing-day-trading-margin-requirements-with-a-modernized-intraday-margin-standard); [orden SEC](https://www.sec.gov/files/rules/sro/finra/2026/34-105226.pdf) |
| Documento FINRA | **Regulatory Notice 26-10** (20-abr-2026), vigente desde **4-jun-2026**, transición hasta **20-oct-2027** | [Snippet] [FINRA RN 26-10](https://www.finra.org/sites/default/files/2026-04/Regulatory-Notice-26-10.pdf) |
| Qué se elimina | Designación PDT, conteo de day trades y mínimo de USD 25.000 | [Snippet] ídem |
| Qué sobrevive | **USD 2.000** de equity para operar con margen. Con menos se puede operar, sin apalancamiento | [Snippet] [FINRA, 12-oct-2026](https://www.finra.org/media-center/blog/an-update-on-finra-forward-rule-modernization-20261012); [FINRA inversores, s/f](https://www.finra.org/investors/insights/intraday-margin-requirements) |
| Cuenta cash | El mínimo de 4210(b)(4) no aplica a operaciones en cuenta cash | [Snippet] [Interpretaciones 4210, vigentes 4-jun-2026](https://www.finra.org/rules-guidance/guidance/interps-4210-202606) |
| Shorts | Toda venta en corto queda sujeta al mínimo de USD 2.000 sin importar el monto, salvo excepciones listadas | [Snippet] ídem |
| Nueva sanción | Déficits intradía reiterados sin cubrir: restricción de 90 días. No cuentan los déficits de hasta el menor entre 5% del equity y USD 1.000 | [Snippet] RN 26-10 |

**Implementación.** IBKR: el mínimo de 25.000 "is no longer required", y las cuentas margin nuevas en general no quedan sujetas a PDT. Las existentes pueden seguir sujetas hasta oct-2027 [Snippet] ([FAQ IBKR, s/f](https://www.interactivebrokers.com/support/faq/articles/30120575)). tastytrade y Schwab figuran como implementados [Snippet, 3º] ([investingintheweb](https://investingintheweb.com/education/how-to-avoid-the-pdt-rule/)). Alpaca y Tradier: [No verificado].

**Contradicción.** La misma FAQ de IBKR conserva texto viejo que exige USD 25.000. Parece contenido previo al cambio.

**Efecto:** la frecuencia intradía deja de ser el obstáculo legal. El obstáculo pasa a ser el salto de USD 1.000 a USD 2.000. En cuenta cash, además, rige la liquidación T+1 y el riesgo de violaciones de good faith [No verificado en esta sesión].

## 2. Interactive Brokers (IBKR)

### Acceso y capital

| Tema | Hallazgo | Fuente |
|---|---|---|
| Argentina | Figura en la lista oficial de países | [Snippet] [IBKR, s/f](https://www.interactivebrokers.com/en/accounts/open-account-country-list.php) |
| Entidad | Probablemente **Interactive Brokers LLC (EE.UU.)**. Una fuente lo afirma y otra dice que no hay asignación pública confirmada | [Snippet, 3º; contradictorio] [rankia](https://www.rankia.com/blog/perspectiva-cripto/7602789-que-plataformas-aceptan-clientes-argentina-para-operar-gas-natural-henry-hub-2026-guia-comparativa-futuros-cme), [finantres](https://finantres.com/interactive-brokers-en-argentina/) |
| Depósito mínimo | Cash: sin mínimo. **Margin: USD 2.000** (IBLLC) | [Snippet] [FAQ IBKR, s/f](https://www.interactivebrokers.com/support/faq/content/minimum-deposit-open-account-interactive-32659392) |
| Shorts en cash | "Shorting not allowed" | [Snippet] [Account Guide, s/f](https://www.interactivebrokers.com/en/accounts/account-guide.php) |
| Opciones en cash | Niveles 1 a 3, pagadas o cubiertas por completo. Niveles 2 a 4 exigen 21 años. Descubiertas: equity neto de USD 2.000 o más | [Snippet] [tipo de cuenta](https://www.interactivebrokers.com/support/faq/content/account-type-needed-trade-options-41550660), [niveles](https://www.interactivebrokers.com/support/faq/content/levels-option-trading-permissions-1421263358) |
| Futuros en cash | **Permitidos, pero sin tasas de margen intradía** (se paga el overnight). Otra página pone N/A para opciones sobre futuros en cash | [Snippet; contradictorio] [márgenes](https://www.interactivebrokers.com/en/trading/margin-futures-fops.php) |
| Perfil para futuros | Evalúan edad, patrimonio líquido, objetivos, conocimiento y experiencia. Con menos de 2 años de experiencia se exige examen (aprobación 60%). **No publican el umbral de patrimonio** | [Snippet] [FAQ](https://www.interactivebrokers.com/support/faq/content/requirements-qualify-futures-trading-permissions-77853153), [API docs](https://www.interactivebrokers.com/campus/ibkr-api-page/web-api-account-management/) |

Los datos de ingresos y patrimonio deben declararse con veracidad. El permiso de futuros no está garantizado.

### Costos

| Concepto | Valor | Fuente |
|---|---|---|
| Acciones EE.UU., Pro Fixed | USD 0,005/acción, **mínimo USD 1,00**, tope 1% del valor | [Snippet] [IBKR](https://www.interactivebrokers.com/en/pricing/commissions-stocks.php) |
| Acciones EE.UU., Pro Tiered | Desde USD 0,0035/acción, **mínimo USD 0,35**, más fees | [Snippet] ídem |
| IBKR Lite | Residentes de EE.UU. (alguna página agrega Singapur). **No para argentinos** | [Snippet] [IBKR](https://www.interactivebrokers.com/en/pricing/commissions-home.php) |
| Opciones EE.UU. | USD 0,65/contrato; 0,25 a 0,50 con primas bajas | [Snippet] [IBKR](https://www.interactivebrokers.com/en/pricing/commissions-options.php) |
| MES / MNQ | USD 0,25 + exchange 0,353 + regulatorio, por lado | [Snippet] [comisión](https://www.interactivebrokers.com/en/pricing/commissions-futures.php?re=amer), [fees CME](https://investors.interactivebrokers.com/en/accounts/fees/CME.php) |
| MET | USD 0,20 + exchange 0,10 + regulatorio, por lado | [Snippet] ídem |
| MBT | USD 0,85 + exchange (¿1,15?; asignación ambigua) | [Snippet; dudoso] ídem |
| Market data | Requiere **USD 500 de equity**; por debajo se apagan los datos | [Snippet] [IBKR docs, ~nov/dic-2026](https://www.interactivebrokers.com/docs/general/market-data-subscriptions/market-data-subscription-minimum-equity-balance-requirements) |
| CME L1 no profesional | ~USD 1,55/mes (otra página: 1,25) | [Snippet; contradictorio] [precios](https://www.interactivebrokers.com/en/pricing/market-data-pricing.php) |
| Bundle EE.UU. + futuros | USD 10/mes, bonificado con USD 30/mes de comisiones | [Snippet] [FAQ](https://www.interactivebrokers.com/support/faq/content/market-data-subscriptions-needed-trading-27277437) |

[Cálculo] Una ida y vuelta en acciones con órdenes de USD 500 cuesta 0,40% (Fixed) o 0,14% (Tiered, sin fees ni spread). Con equity inicial de USD 1.000, una caída del 50% corta también los datos de mercado.

### Futuros: qué entra en USD 1.000

Nocional [Cálculo] con cierres del 28-dic-2026: S&P 7.419 y BTC ~48.615 ([Snippet, 3º](https://portfolio-terminal.com/markets/stock-market-close/december-28-2026)); ETH ~1.553 ([Snippet, 3º](https://www.marketalleys.com/post/marketalleys-closing-tape-2026-12-28)). NDX ~27.500 es estimación propia a partir de QQQ 678,67.

| Contrato | Nocional aprox. | Margen encontrado | ¿Entra? |
|---|---|---|---|
| MES (5 × S&P) | USD 37.100 | CME mantenimiento ~USD 2.623 long / 2.293 short ([CME, 1-dic-2026](https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.margins.html)). IBKR: overnight 2.658 a 3.550, intradía 1.861 a 2.485, según copia | **No** |
| MNQ (2 × NDX) | ~USD 55.000 | IBKR overnight 4.852, intradía 3.397 (s/f); un tercero da 6.744 y 4.721 | **No** |
| MBT (0,1 BTC) | USD 4.860 | 1.894 ([LPF, 30-oct-2026](https://lpfutures.com/micro-bitcoin-futures-contract/)); otras fuentes, de 1.745 a 5.500 | **No** |
| MET (0,1 ETH) | USD 155 | IBKR ~89 inicial, s/f ([tabla](https://brokerage.ibkr.com/en/trading/margin-futures-fops.php?hm=us&ex=us&rgt=0&rsk=1&pm=0&rst=101004110808&relp=49560)); Schwab 116 al [24-mar-2026](https://www.schwab.com/learn/story/micro-bitcoin-and-ether-futures-offer-small-bites-crypto) | **Sí** |
| QSPX (1 × S&P) | USD 7.420 | IBKR ~455 a 560 según copia s/f | Justo: ~7x con un solo contrato |
| QNDX (0,10 × NDX) | ~USD 2.750 | No encontrado | Probable |
| QBTC (0,01 BTC) | USD 486 | IBKR ~224 a 394 según copia s/f | **Sí** |
| QETH (0,20 ETH) | USD 311 | No encontrado | Probable |

Tamaños de los "Q": [CME FAQ Spot-Quoted Futures, s/f](https://www.cmegroup.com/articles/faqs/faq-spot-quoted-futures.html) [Snippet]. **Son la única vía hallada para tener long y short regulado con USD 1.000 en IBKR sin cuenta margin de acciones.** Falta confirmar vencimientos listados, liquidez, spread, costo de financiamiento, permiso para argentinos y margen vigente.

[Cálculo] MET: ~USD 0,30 por lado más regulatorio es ~0,4% ida y vuelta sobre el nocional. Resulta caro para alta frecuencia. QSPX: un movimiento adverso de 5% equivale a −USD 371, o 37% del capital.

Los márgenes de USD 50 para micros son tasas intradía de brokers como Tradovate, no del exchange. Con USD 1.000 y un MES, el apalancamiento sería de ~37x [Cálculo].

### API y autonomía

- **TWS / IB Gateway:** reinicio diario automático de lunes a sábado. **El domingo un humano debe reautenticar.** IBKR no soporta login automático ni ejecución headless [Snippet] ([guía, s/f](https://www.ibkrguides.com/traderworkstation/auto-restart-considerations.htm), [descarga TWS](https://www.interactivebrokers.com/docs/tws-api/doc/download-tws)). La autonomía 24/7 total no es alcanzable por vía soportada; ~6 días y medio sí.
- **Web API:** OAuth solo para organizaciones. El retail usa Client Portal Gateway con login manual diario [Snippet, IBKR ago-2025] ([docs](https://www.interactivebrokers.com/campus/ibkr-api-page/webapi-doc/), [FAQ gateway](https://www.interactivebrokers.com/docs/web-api/authentication/cpgw/client-portal-gateway-faq)). Es peor opción que IB Gateway.
- **Una sola sesión por username:** entrar desde el celular con el mismo usuario puede tumbar al bot [Snippet] ([docs](https://www.interactivebrokers.com/docs/web-api/authentication/multiple-sessions)).
- **Sin permiso de retiro:** el titular individual no puede otorgar derechos de Funding a usuarios agregados [Snippet] ([IBKR Campus](https://www.interactivebrokers.com/campus/trading-lessons/adding-users-and-access-rights/)). Diseño sugerido: **segundo usuario solo de trading para el bot**. La página está orientada a asesores, así que hay que confirmarlo en Client Portal.
- **Paper:** exige cuenta real IBKR Pro abierta **y fondeada** [Snippet] ([Web API](https://www.interactivebrokers.com/campus/ibkr-api-page/webapi-doc/)).

### Riesgo de deuda: incompatible con "no contraer deudas" si se usa margen

- IBKR no hace margin calls; liquida en tiempo real a mercado [Snippet] ([FAQ](https://www.interactivebrokers.com/support/faq/articles/liquidation-23599325)).
- El contrato hace responsable al cliente por el déficit posterior a la liquidación, con intereses y costos de cobranza [Snippet, versiones institucional/IRA/UK] ([acuerdo](https://ndcdyn.interactivebrokers.com/Universal/servlet/Registration.formSampleView?file=registration_1%2Fus_institutional_agreement.html)).
- **No encontré protección de saldo negativo** en IBLLC. No es prueba de ausencia, pero hay que diseñar como si no existiera.
- Riesgo de deuda prácticamente nulo: acciones long y opciones compradas, en cuenta cash. Con futuros o shorts la deuda es posible aun con stops, por gaps.

## 3. Argentina

| Plataforma | API | Costos y límites | Veredicto |
|---|---|---|---|
| **IOL, API clásica** | REST con token; `POST /api/v2/Operar/Comprar`, `GET /api/v2/EstadodeCuenta`. Requiere habilitación previa [Snippet] ([IOL](https://www.invertironline.com/api), [tarifas](https://www.invertironline.com/tarifas)) | 25.000 llamadas/mes sin cargo [Snippet, 3º] ([rankia](https://www.rankia.com.ar/blog/trading-argentina/6969178-tarifario-comisiones-iol-invertir-online)) | Funcional |
| **IOL, API nueva v1** | REST + WebSocket, anunciada como **gratuita**; órdenes limit/market en BCBA, NYSE y NASDAQ, con estimador de comisión [Snippet] ([portal](https://developers.iolinversiones.com/), [spec](https://api.iolinversiones.com/llms.txt)) | Un cliente no oficial advierte que puede cambiar sin aviso ([pyIol2](https://github.com/ezeprimo/pyIol2)) | Mejor opción local |
| **A3 (ex Matba Rofex) / Primary** | REST, WebSocket y FIX; demo gratuita en reMarkets; producción vía Primary o el broker [Snippet] ([rRofex](https://matbarofex.github.io/rRofex/), [pyRofex](https://github.com/UrielPaluch/pyRofex)) | Costo de producción: [No verificado]. Una ALyC indica homologación previa ([Eco Valores](https://ecovalores.com.ar/consultas.php)) | Buen sandbox; producción incierta |
| **PPI** | SDK `ppi-client` con sandbox y claves [Snippet] ([docs](https://itatppi.github.io/ppi-official-api-docs/api/documentacionPython), [PyPI](https://pypi.org/project/ppi-client/1.1.1)) | Costo y derivados: [No verificado] | Alternativa a IOL |
| **Cocos, Balanz, Bull** | No encontré API oficial para clientes | [No verificado] | Descartar salvo confirmación |

**Costos de IOL.** 0,5% (Gold), 0,3% (Platinum) y 0,1% (Black) más IVA y derechos [Snippet, 3º] ([comparativa 2026](https://riesgocontrolado.com.ar/inversiones/comisiones-brokers-argentina/)). Un tercero indica 0,25% para Gold: **contradicción**, vale el tarifario oficial. [Cálculo] En Gold, 0,5% + IVA 21% da ~1,21% ida y vuelta antes de derechos y spread: **inviable para rotación semanal alta**. IOL anuncia bonificación del 100% de su comisión en opciones [Snippet, s/f] ([IOL](https://www.invertironline.com/productos/opciones)); no confirmé que la API las soporte.

**Derivados.** Dólar futuro (DLR): contrato de USD 1.000, garantía de 15 a 20% [Snippet, 3º] ([blog, 2026](https://valordolarblue.ar/blog/dolar-futuro)). Por tamaño, entra. IOL: 0,15% del contrato según una página de ~4 años [Snippet, vieja]. Liquida en pesos con ajuste diario, por lo que agrega riesgo ARS.

**[No verificado]:** short minorista en BYMA, cauciones, opciones y futuros por la API de IOL, y micro contratos en A3. Las cauciones tomadoras son deuda.

## 4. Alternativas internacionales

| Broker | ¿Argentina? | Mínimos y shorts | API | Veredicto |
|---|---|---|---|---|
| **Alpaca** | Sin confirmación oficial. Terceros: acepta todo salvo restringidos, y Argentina no figura entre ellos ([proptraderz](https://www.proptraderz.com/brokers/alpaca/)); BrokerChooser lo recomienda en [Argentina 2026](https://brokerchooser.com/best-brokers/best-brokers-for-algo-trading-in-argentina) | Desde USD 1 ([soporte](https://alpaca.markets/support/alpaca-minimum-deposit)); margen y **shorts desde USD 2.000** ([docs](https://docs.alpaca.markets/us/docs/account-plans)). Wire saliente USD 35 ([tarifario, 11-dic-2026](https://files.alpaca.markets/disclosures/library/BrokFeeSched.pdf)) | REST/WebSocket | **Primer candidato a confirmar** |
| **tastytrade** | Sí en listas de terceros ([Option Alpha](https://docs.optionalpha.com/technical-documentation/platform/supported-countries)); lista oficial no visible | Cuenta cash o margin, con futuros ([oficial](https://tastytrade.com/learn/accounts/account-types/international-account/)); margen USD 2.000 (3º) | OAuth personal, access token de 15 min con refresh ([docs](https://developer.tastytrade.com/docs/authentication/oauth2/)). Costo contradictorio | **Segundo candidato** |
| **Tradovate / NinjaTrader** | Contradictorio: blogs argentinos dicen que sí ([cripto-contador](https://cripto-contador.com/analisis-tecnico/ninja-trader-y-residentes-argentinos/)); una ayuda de terceros lo limita a EE.UU. | Sin mínimo, micros desde USD 50 intradía ([sitio](https://www.tradovate.com/)) | **Exige USD 1.000 o más** al generar la clave ([soporte](https://support.tradovate.com/s/article/Tradovate-API-Access?language=en_US)) + USD 25/mes (3º); datos aparte | Descartar: 2,5% mensual de costo fijo y sin colchón |
| **Tradier** | Sí según Option Alpha (3º) | Margin USD 2.000 ([soporte](https://support.tradier.com/are-there-any-requirements-to-open-an-account-at-tradier-brokerage)); cargo de USD 20/mes con menos de 2 trades ([Finder](https://www.finder.com/tradier)) | REST | Reserva |
| **Schwab Intl.** | [No verificado] | USD 0 según [oficial](https://international.schwab.com/); 25.000 según un tercero | No verificada para no residentes | Descartar |
| **Webull** | No disponible, según [un tercero](https://investingintheweb.com/investment-apps/webull-argentina) | – | Sí | Descartar |
| **OANDA** | Argentina **no figura** en la lista BVI ([oficial, s/f](https://help.oanda.com/bvi/en/faqs/eligible-ogm-countries-bvi.htm)) | – | – | Descartar |
| **Saxo** | Acceso directo no confirmado; alianza con PPI desde 2019 ([Saxo](https://www.home.saxo/content/commentaries/pressrelease/saxo-bank-announces-first-white-label-partnership-in-argentina-07062019)) | – | – | Descartar |
| **Kalshi** | **Un juzgado porteño ordenó el bloqueo nacional en dic-2026** ([mdzol, 11-dic](https://mdzol.com/policiales/2026/12/11/apuestas-ilegales-la-justicia-portena-ordeno-bloquear-la-plataforma-kalshi-2001634.html), [Forbes AR](https://www.forbesargentina.com/negocios/kalshi-presion-argentina-suma-cerco-judicial-sobre-gigante-apuestas-n104598)) | – | – | **Excluir** |

Todo en esta tabla es [Snippet]; s/f salvo indicación.

## 5. Decisión recomendada

1. **Con USD 1.000 exactos no hay margen Reg T ni shorts de acciones.** El diseño "long/short apalancado en acciones" necesita USD 2.000, con colchón por encima para que una pérdida no lo deshabilite. Alternativa: exposición bajista con puts compradas o ETFs inversos en cuenta cash (sujeto a permisos).
2. **Broker primario: IBKR Pro, cuenta cash, plan Tiered.** Es el único con aceptación de Argentina vista en una lista oficial, vía snippet. Rotación baja y órdenes de USD 300 a 500.
3. **Si se exige short:** evaluar MET/QBTC/QETH en IBKR. Contradice "sin deuda" salvo sobrecolateralización fuerte.
4. **Alpaca:** pedir confirmación escrita de elegibilidad. No encontré que documente login humano semanal, lo que la haría mejor para autonomía [No verificado].
5. **IOL:** válida para CEDEARs de baja rotación, no para trading frecuente.
6. **Autonomía:** presupuestar una intervención humana semanal (2FA del domingo) y un modo seguro sin posiciones riesgosas si no ocurre.

## 6. Verificar a mano antes de comprometer capital

- [ ] Entidad contratante de IBKR y cláusula de déficit del contrato que se firme.
- [ ] Tabla de márgenes de IBKR del día: MET, QBTC, QETH, QSPX. Si una cuenta cash puede operarlos.
- [ ] Permisos concedidos con el perfil real, y segundo usuario sin Funding.
- [ ] RN 26-10 y Attachment A completos.
- [ ] Alpaca y tastytrade: elegibilidad de Argentina por escrito y shorts.
- [ ] Tarifario y API de IOL: opciones, futuros y límites.
