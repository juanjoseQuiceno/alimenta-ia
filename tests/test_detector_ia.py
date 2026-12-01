from pathlib import Path

import numpy as np

from src.detector_ia import ADVERTENCIA, alertas, evaluar, metricas

CSV = Path(__file__).resolve().parent.parent / "data" / "lotes_ejemplo.csv"


def test_rf05_dataset_tiene_al_menos_30_lotes_con_atipicos_etiquetados():
    r = evaluar(CSV)
    assert r["n_total"] >= 30 and r["anomalias_prueba"] >= 1


def test_rf05_alertas_incluyen_advertencia_de_uso_orientativo():
    a = alertas(CSV)
    assert a and all(x["aviso"] == ADVERTENCIA for x in a)


def test_rnf03_evaluacion_es_reproducible_con_semilla():
    assert evaluar(CSV) == evaluar(CSV)


def test_rf05_metricas_recall_y_precision_formula():
    m = metricas(np.array([1, 1, 0, 0]), np.array([1, 0, 1, 0]))
    assert m["recall"] == 0.5 and m["precision"] == 0.5
