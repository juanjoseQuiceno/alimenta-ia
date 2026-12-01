"""Detector de lotes atípicos con IsolationForest (GH-03 · RF-05).

ADVERTENCIA: las alertas son apoyo analítico orientativo. No sustituyen controles de
inocuidad, evaluación de laboratorio ni decisiones de profesionales responsables.
Un lote atípico no implica por sí solo defecto ni riesgo sanitario.
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from .generar_datos import PRODUCTOS

ADVERTENCIA = (
    "ADVERTENCIA: alerta orientativa de IA sobre datos sintéticos; no sustituye controles "
    "de inocuidad, laboratorio ni decisión profesional."
)
SEMILLA = 42
PARAMS = {"n_estimators": 200, "contamination": 0.15, "random_state": SEMILLA}


def cargar_filas(ruta: str | Path) -> list[dict]:
    with open(ruta, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def caracteristicas(filas: list[dict]) -> np.ndarray:
    """Variables numéricas: tasa de defectos (%) y desviación de temperatura frente al objetivo del producto."""
    X = []
    for f in filas:
        tasa = 100 * int(f["defectuosas"]) / int(f["producidas"])
        desv = float(f["temperatura"]) - PRODUCTOS[f["producto"]]
        X.append([tasa, desv])
    return np.array(X)


def entrenar(X: np.ndarray):
    escalador = StandardScaler().fit(X)
    modelo = IsolationForest(**PARAMS).fit(escalador.transform(X))
    return escalador, modelo


def predecir(escalador, modelo, X: np.ndarray) -> np.ndarray:
    """1 = atípico (alerta), 0 = normal."""
    return (modelo.predict(escalador.transform(X)) == -1).astype(int)


def metricas(y_real: np.ndarray, y_pred: np.ndarray) -> dict:
    tp = int(((y_real == 1) & (y_pred == 1)).sum())
    fn = int(((y_real == 1) & (y_pred == 0)).sum())
    fp = int(((y_real == 0) & (y_pred == 1)).sum())
    tn = int(((y_real == 0) & (y_pred == 0)).sum())
    return {
        "TP": tp, "FN": fn, "FP": fp, "TN": tn,
        "recall": tp / (tp + fn) if tp + fn else None,
        "precision": tp / (tp + fp) if tp + fp else None,
    }


def evaluar(ruta: str | Path, prueba: float = 0.3) -> dict:
    """Entrena con el 70 % y evalúa con el 30 % reservado (estratificado, semilla fija)."""
    filas = cargar_filas(ruta)
    X = caracteristicas(filas)
    y = np.array([int(f["anomalia_etiqueta"]) for f in filas])
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=prueba, stratify=y, random_state=SEMILLA)
    esc, mod = entrenar(Xtr)
    res = metricas(yte, predecir(esc, mod, Xte))
    res.update({"n_total": len(filas), "n_entrenamiento": len(Xtr), "n_prueba": len(Xte),
                "anomalias_prueba": int(yte.sum()), "parametros": dict(PARAMS)})
    return res


def alertas(ruta: str | Path) -> list[dict]:
    """Entrena con todos los lotes y devuelve los lotes marcados con la advertencia de uso (RF-05)."""
    filas = cargar_filas(ruta)
    X = caracteristicas(filas)
    esc, mod = entrenar(X)
    pred = predecir(esc, mod, X)
    return [{"codigo": f["codigo"], "producto": f["producto"], "aviso": ADVERTENCIA}
            for f, p in zip(filas, pred) if p == 1]
