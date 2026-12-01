# Informe de métricas (generado por `python -m src.informe`)

Resultado pytest: `20 passed in 1.82s`

| Indicador | Valor obtenido | Meta | Cumple |
|---|---|---|---|
| Aprobación de pruebas | 100.0 % (20/20) | 100 % | Sí |
| Cobertura de requisitos (RF con prueba) | 100.0 % (5/5) | ≥ 90 % | Sí |
| PR revisados | 100.0 % (3/3) | 100 % | Sí |
| Cumplimiento de tareas | 100.0 % (4/4) | ≥ 80 % | Sí |
| Tasa de defectos global (producción) | 3.4 % | Analizar tendencia | n/a |
| IA · recall (prueba, n=18) | 1.00 (TP=3, FN=0) | Reportar con límites | n/a |
| IA · precisión (prueba) | 1.00 (FP=0) | Reportar con límites | n/a |

## Tasa de defectos por producto (datos sintéticos)
| Producto | Lotes | Tasa (%) |
|---|---|---|
| Galletas de avena | 15 | 4.53 |
| Jugo de mango | 15 | 2.2 |
| Pan tajado | 15 | 3.77 |
| Yogur natural | 15 | 3.11 |

## IA: configuración y límites
- Modelo: IsolationForest, parámetros {'n_estimators': 200, 'contamination': 0.15, 'random_state': 42}; variables escaladas: tasa de defectos y desviación de temperatura frente al objetivo del producto.
- Partición estratificada: 42 lotes de entrenamiento, 18 de prueba (3 atípicos de referencia).
- Límite: el conjunto es sintético y los atípicos se generaron muy separados; con solo 3 positivos en prueba, el recall no generaliza a datos reales.
