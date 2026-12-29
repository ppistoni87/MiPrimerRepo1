---
name: atl-preregistro
description: Preregistra una hipótesis de trading antes de ver datos, para que el Sharpe deflactado cuente todos los ensayos. Usar antes de cualquier backtest, cambio de parámetro o estrategia nueva.
---
# Preregistro

Crear `research/AAAA-MM-DD-nombre.md` y commitearlo antes de correr nada. Campos obligatorios:

1. **Quién paga.** Qué participante pierde el dinero que ganás y por qué va a seguir haciéndolo. Sin respuesta, no hay hipótesis.
2. **Parámetros fijos**, universo, frecuencia, costos por lado y fuente de datos.
3. **Ensayos.** Cuántas variantes (máximo 5) y total acumulado según `research/ensayos.csv`.
4. **Período** de exploración y de reserva.
5. **Qué la refuta.** Un número, escrito antes.
6. **Costo contra ventaja.** Retorno bruto esperado de al menos 3 veces el costo total. Si no llega, no se corre.

Si la señal usa un LLM, cualquier dato anterior al corte de conocimiento del modelo es inválido: solo sirve la prueba hacia adelante.

Después de correr: anotar cada ensayo en `research/ensayos.csv` y todo cambio en "Desvíos". Ejemplo completo: `docs/preregistro.md`.
