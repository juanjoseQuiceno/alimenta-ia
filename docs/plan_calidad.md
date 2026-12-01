# Plan de calidad (línea base LB-0)

| Objetivo de calidad | Control preventivo | Prueba o evidencia | Responsable | Criterio de aceptación |
|---|---|---|---|---|
| Evitar registros inválidos | Validación en el registro; revisión de PR | Pruebas `test_produccion.py` (normal, cero, negativos, defectuosas > producidas) | Alexánder Mesa Gómez (QA) | 100 % de pruebas obligatorias aprobadas |
| Asegurar cambios trazables | Rama por ticket, commit convencional, PR revisado, `main` solo vía PR | Historial Git, `docs/tickets.md` | Juan Jose Quiceno Marin (Config.) | 100 % de cambios integrados con ticket y PR revisado |
| Detectar fallas de IA | Datos sintéticos etiquetados, semilla fija, advertencia de uso | Evaluación recall/precisión en `test_detector_ia.py` e informe | Alexánder Mesa Gómez (QA) | Valor reportado con límites; advertencia presente |

**Criterios de salida de la versión:** cero defectos críticos abiertos, pruebas obligatorias aprobadas y PR revisados.
