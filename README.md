# ALIMENTA-IA

Prototipo educativo para **NutriAlimentos S.A.S.** (empresa simulada): registro de lotes,
indicadores de calidad de producción y detección de lotes atípicos con IA.

> Taller académico · Administración de Proyectos de Software (IS953) · UTP.
> **Todos los datos son sintéticos.** Las alertas de IA son apoyo analítico y no sustituyen
> controles de inocuidad, evaluación de laboratorio ni decisiones de profesionales responsables.

## Estructura
```
src/    app.py, produccion.py, calidad.py, detector_ia.py, generar_datos.py
tests/  test_produccion.py, test_calidad.py, test_detector_ia.py
data/   lotes_ejemplo.csv (solo sintético)
docs/   requisitos, planes de calidad/medición/configuración, auditoría, notas de versión
```

## Uso
```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
python -m src.app            # tablero y alertas sobre data/lotes_ejemplo.csv
```

## Convenciones
- Ramas: `feature/GH-NN-descripcion`; `main` solo recibe cambios por Pull Request.
- Commits: Conventional Commits con ticket, p. ej. `feat(GH-01): registro y validacion de lotes`.
- Versiones: etiquetas anotadas `vX.Y.Z`.
