# Brokers y fondeo

Fuentes, fechas y contradicciones en los anexos [A](anexos/A-brokers.md) y [B](anexos/B-cripto-fondeo-impuestos.md). La red de esta sesión bloqueó los sitios de IBKR, IOL, FINRA, los exchanges, ICBC y Takenos. Salvo la norma de la CNV y la ley de Ganancias, **todo es resumen de buscador, no lectura directa**. Hay que confirmarlo a mano antes de fondear.

## Recomendación

1. **Kraken Derivatives, condicionado a tres confirmaciones**: que el menú de derivados aparezca con KYC argentino y sin VPN, qué dicen los términos sobre saldo negativo, y mínimos y margen aislado disponibles.
2. **Binance USDT-M** si Kraken no pasa, en margen aislado y sin Multi-Assets Mode.
3. **IBKR queda para una segunda etapa**, con más de USD 2.000.

IBKR no sirve para este experimento tal como está planteado. Con USD 1.000 no hay margen ni ventas en corto de acciones, y ningún micro de índice entra de un día para otro. Además, un humano tiene que reautenticar todos los domingos.

## Comparativa

| | Kraken Derivatives | Binance USDT-M | Hyperliquid | IBKR Pro | IOL | Alpaca |
|---|---|---|---|---|---|---|
| Argentina | No figura excluida; sin confirmar en cuenta | Terceros dicen que sí | Listas contradictorias | En lista oficial de países | Local | Sin confirmación oficial |
| Registro CNV | PSAV 155 | PSAV 76 | No encontrado | No encontrado | ALyC [conocimiento previo, sin verificar] | No |
| Long y short con USD 1.000 | Sí, perpetuos | Sí, perpetuos | Sí, perpetuos | No en acciones; sí MET o QBTC, por confirmar | No verificado | No: desde USD 2.000 |
| Costo taker por lado | 0,05% | 0,05% | 0,045% | USD 0,35 mínimo por orden | ~0,6% con IVA | No verificado |
| Mínimo por orden | No verificado | 50 USDT en BTC, 5 general | USD 10 | – | – | USD 1 |
| Saldo negativo | Declara que nunca baja de cero | Fondo de seguro, salvo Multi-Assets | No verificado | **El cliente responde por el déficit** | – | No verificado |
| Clave sin retiro | Sí | Sí | Sí, agent wallet | Segundo usuario, por confirmar | No verificado | No verificado |
| Corte automático de órdenes | Global | Por símbolo | Sí | No encontrado | No | No verificado |
| Autonomía 24/7 | Sí | Sí | Sí | No: login humano semanal | No | Horario de mercado |

Kalshi queda excluida: un juzgado porteño ordenó su bloqueo en diciembre de 2026.

**PSAV no es un aval.** El registro no significa que la CNV supervise los derivados. No encontré una norma que prohíba a un residente operar perpetuos por cuenta propia. Tampoco una que lo autorice en forma expresa: la excepción a título personal habla de intercambiar criptoactivos, no de derivados.

**"Sin deuda" no está garantizado por contrato en ningún lado.** Lo sostiene el diseño: subcuenta con solo el capital experimental, margen aislado, apalancamiento bruto de 1x, sin préstamos ni opciones vendidas, y tarjeta o cuenta bancaria sin débito automático vinculado.

**La regla de USD 25.000 para day trading fue reemplazada.** La SEC aprobó el cambio en abril de 2026, rige desde junio y los brokers tienen hasta octubre de 2027 para adaptarse. Sobrevive el mínimo de USD 2.000 para margen y ventas en corto. Mucho contenido en internet sigue desactualizado.

## Fondeo de USD 1.000

| Ruta | Costo estimado | Lectura |
|---|---|---|
| Pesos → USDT o USDC → exchange | USD 58 a 77 | Casi todo es brecha cripto/oficial; se recupera en parte al volver |
| Pesos → USDC → IBKR | USD 60 a 85 | Retención de 30 días hábiles para retirar |
| USDC ya disponible → IBKR | USD 4 a 10 | La más barata si ya tenés USDC |
| Takenos por ACH → IBKR | USD 30 | 3% para argentinos. **No verificado quién figura como ordenante**: IBKR puede rechazar depósitos de terceros |
| ICBC por SWIFT → IBKR | USD 80 a 137 | 8% a 14% del capital perdido antes de operar |

**Takenos e ICBC, los dos caminos del diseño original, son los que más cuestan en pérdida segura.** Solo tienen sentido si el destino es IBKR.

Antes de comprar dólar oficial, preguntarle al banco por la declaración jurada: comprar en el mercado oficial bloquea operar MEP y CCL por 90 días, y girar al exterior tiene su propia declaración (A 8417). No pude leer la A 8531, que es más nueva.

## Impuestos

- Cripto al contado: 15%.
- Perpetuos: mi lectura de los artículos 8 y 48 j) es escala de 5% a 35%, y las pérdidas solo compensan ganancias de derivados. **Es interpretación y necesita contador.**
- El motor exporta desde el primer día cada ejecución, comisión, funding y tipo de cambio.

## Verificación manual antes de fondear

- [ ] Menú de derivados habilitado, sin VPN
- [ ] Número de PSAV en el registro oficial de la CNV
- [ ] Cláusula de saldo negativo en los términos
- [ ] Mínimos, comisiones y margen aislado leídos por API
- [ ] Depósito de prueba **y retiro de prueba** antes del monto completo
- [ ] Consulta con contador sobre perpetuos
