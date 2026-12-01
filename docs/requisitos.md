# Requisitos (línea base LB-0)

| ID | Requisito / criterio de aceptación | Prioridad |
|----|------------------------------------|-----------|
| RF-01 | Registrar lote con identificador único, fecha, producto y cantidades válidas. | Alta |
| RF-02 | Calcular % defectos = (defectuosas / producidas) × 100. | Alta |
| RF-03 | Consultar historial de lotes y filtrar por producto. | Media |
| RF-04 | Mostrar tablero con tasa de defectos y conteo de lotes. | Media |
| RF-05 | Marcar lotes atípicos con IA y mostrar advertencia de uso orientativo. | Media |
| RNF-01 | No aceptar unidades negativas ni defectuosas > producidas. | Alta |
| RNF-02 | Cada cambio integrado tiene ticket, PR y pruebas asociadas. | Alta |
| RNF-03 | Resultados reproducibles: dependencias y datos de prueba versionados. | Alta |
| RNF-04 | Sin secretos ni datos reales sensibles en el repositorio. | Alta |

## Riesgos priorizados (probabilidad 1–5 × impacto 1–5)
| ID | Riesgo | P | I | Nivel | Respuesta |
|----|--------|---|---|-------|-----------|
| R-01 | Registros inválidos (negativos, defectuosas > producidas) contaminan indicadores | 4 | 4 | 16 | Validación en `validar_lote` + pruebas (RNF-01) |
| R-02 | Cambios sin trazabilidad (commits sin ticket, merges sin revisión) | 3 | 4 | 12 | Convención de ramas/commits, PR con revisión (RNF-02) |
| R-03 | Falsas alertas o alertas omitidas de IA se tomen como decisión sanitaria | 3 | 5 | 15 | Advertencia obligatoria, recall/limitaciones reportados (RF-05) |
