# Plan de configuración

## Elementos de configuración (SCI)
| ID SCI | Elemento | Ubicación | Responsable | Versión / línea base |
|---|---|---|---|---|
| SCI-01 | Código fuente | src/ | Juan Jose Quiceno Marin | LB-0 (estructura) → v1.0.0 |
| SCI-02 | Pruebas | tests/ | Alexánder Mesa Gómez | LB-0 → v1.0.0 |
| SCI-03 | Datos sintéticos | data/ | Juan Jose Quiceno Marin | v1.0.0 |
| SCI-04 | Documentación | docs/ | Alexánder Mesa Gómez | LB-0 → v1.0.0 |
| SCI-05 | Dependencias | requirements.txt | Juan Jose Quiceno Marin | LB-0 → v1.0.0 |

## Convenciones
- Rama: `feature/GH-NN-descripcion` desde `main`; `main` protegido (solo PR revisado).
- Commit: `tipo(GH-NN): descripcion` (feat, fix, test, docs, chore).
- PR: título con ticket, descripción con criterios y evidencia de pytest; revisa la otra persona.
- Línea base inicial **LB-0**: etiqueta `lb-0` sobre el primer commit.
- Versión: etiqueta anotada `v1.0.0` solo si se cumple el criterio de liberación.
