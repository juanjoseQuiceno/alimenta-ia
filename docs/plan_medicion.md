# Plan de medición (ISO/IEC/IEEE 15939: qué, cómo, de dónde, meta y responsable)

| Ámbito | Indicador | Fórmula / método | Fuente | Meta de clase | Responsable |
|---|---|---|---|---|---|
| Software (producto) | Aprobación de pruebas | pruebas aprobadas / ejecutadas × 100 | `pytest` | 100 % | Alexánder Mesa Gómez |
| Software (producto) | Cobertura de requisitos | RF con prueba / RF totales × 100 | `docs/trazabilidad.md` (nombres `test_rfNN_*`) | ≥ 90 % | Alexánder Mesa Gómez |
| Proceso | PR revisados | PR aprobados / PR integrados × 100 | `docs/pull_requests/` y `git log --merges` | 100 % | Juan Jose Quiceno Marin |
| Proyecto | Cumplimiento de tareas | tareas terminadas / comprometidas × 100 | `docs/tickets.md` | ≥ 80 % | Juan Jose Quiceno Marin |
| Producción | Tasa de defectos | defectuosas / producidas × 100 | `data/lotes_ejemplo.csv` | Analizar tendencia (sin meta industrial real) | Juan Jose Quiceno Marin |
| IA | Recall de anomalías | TP / (TP + FN), con etiquetas de prueba | dataset sintético etiquetado | Reportar valor y límites | Alexánder Mesa Gómez |

**No confundir:** los defectos del software (fallas de pruebas) y las unidades defectuosas de fábrica son medidas distintas.
Todos los valores se regeneran con `python -m src.informe` (reproducible, semilla 42).
