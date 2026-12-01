"""Genera datos SINTÉTICOS de lotes (semilla fija; RNF-03, RNF-04). No contiene datos reales."""
from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path

import numpy as np

SEMILLA = 42
PRODUCTOS = {  # temperatura objetivo de proceso (°C), valores ficticios
    "Galletas de avena": 180.0,
    "Pan tajado": 190.0,
    "Jugo de mango": 85.0,
    "Yogur natural": 43.0,
}
N_LOTES = 60
N_ANOMALOS = 9


def generar(n: int = N_LOTES, n_anomalos: int = N_ANOMALOS, semilla: int = SEMILLA) -> list[dict]:
    rng = np.random.default_rng(semilla)
    productos = list(PRODUCTOS)
    anomalos = set(rng.choice(n, size=n_anomalos, replace=False).tolist())
    filas = []
    inicio = date(2026, 9, 1)
    for i in range(n):
        producto = productos[i % len(productos)]
        producidas = int(rng.integers(800, 1201))
        if i in anomalos:
            tipo = i % 3
            tasa = rng.uniform(0.09, 0.15) if tipo != 1 else rng.uniform(0.01, 0.04)
            desv = rng.normal(0, 1.0) if tipo == 0 else rng.choice([-1, 1]) * rng.uniform(7, 11)
            etiqueta = 1
        else:
            tasa = rng.uniform(0.01, 0.04)
            desv = rng.normal(0, 1.2)
            etiqueta = 0
        filas.append({
            "codigo": f"L-{i + 1:03d}",
            "fecha": (inicio + timedelta(days=i)).isoformat(),
            "producto": producto,
            "producidas": producidas,
            "defectuosas": int(round(producidas * tasa)),
            "temperatura": round(PRODUCTOS[producto] + float(desv), 1),
            "anomalia_etiqueta": etiqueta,
        })
    return filas


def escribir(ruta: str | Path) -> None:
    filas = generar()
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)


if __name__ == "__main__":
    escribir(Path(__file__).resolve().parent.parent / "data" / "lotes_ejemplo.csv")
