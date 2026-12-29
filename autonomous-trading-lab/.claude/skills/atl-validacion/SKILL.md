---
name: atl-validacion
description: Aplica la batería de validación y decide si una estrategia avanza de etapa (backtest, paper, capital mínimo, escala). Usar al terminar un backtest, al cerrar un período de paper o antes de subir capital.
---
# Validación y promoción

Funciones en `sim/validation.py`: `dsr`, `pbo`, `boot`. Motor de referencia en `sim/backtest.py`.

| Puerta | Condición (se cumplen todas) |
|---|---|
| G1 Backtest | Sharpe neto > 0 con costos 2x; DSR >= 0,95 con N real; PBO <= 0,10 si hubo selección; mayoría de años positivos; positiva sin sus 10 mejores días |
| G2 Reserva | Una sola apertura. Sharpe > 0 y caída máxima dentro del percentil 95 del bootstrap |
| G3 Paper | 60 días y 100 órdenes; costo real <= 1,5 veces el modelado; 0 órdenes sin gate; 0 diferencias de conciliación abiertas; simulacros de kill switch superados |
| G4 Capital mínimo | 90 días con riesgo a la mitad; retorno dentro del intervalo 5-95 del bootstrap; firma de una persona |

G3 valida ejecución y costos, no ventaja: con Sharpe 1 hacen falta 2,7 años para rechazar el azar al 95%. No presentar un paper positivo como prueba de alfa.

Resultado: PASA o NO PASA por puerta, con el número al lado. Después, revisión con el agente `revisor-adversarial`. La promoción la firma una persona.
