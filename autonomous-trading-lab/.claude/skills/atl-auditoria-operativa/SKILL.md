---
name: atl-auditoria-operativa
description: Interpreta el informe diario de conciliación del motor y redacta el reporte. Usar en la corrida diaria, después de un corte o cuando algo no concilia.
---
# Auditoría operativa diaria

Los cálculos ya vienen hechos por `engine/audit.py` en `audit_report.json`. Verificar que cada campo exista; si falta uno, `pedir_pausa`.

1. **Integridad.** La cadena de hashes del libro valida. Si no, `pedir_pausa`.
2. **Conciliación.** Posiciones, efectivo y órdenes del libro contra el exchange. Diferencia tolerada: 0 unidades, 0,1% del efectivo.
3. **Gate.** Toda orden enviada tiene una decisión de gate anterior y la misma versión de política.
4. **Costos.** Comisión, deslizamiento y funding reales contra modelados. Alerta si superan 1,5 veces.
5. **Deriva.** Retorno acumulado contra el intervalo 5-95 del bootstrap. Fuera por abajo: `pedir_pausa`.
6. **Latidos.** Huecos del watchdog mayores a 2 minutos.

Reporte de 10 líneas como máximo: estado, resultado en USD y %, caída actual contra límite, costos, anomalías. Sin pronósticos ni recomendaciones de compra o venta.
