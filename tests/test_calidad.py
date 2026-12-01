from datetime import date
from pathlib import Path

import pytest

from src.calidad import resumen_lotes, tablero, tasa_global
from src.produccion import RegistroLotes, cargar_csv

CSV = Path(__file__).resolve().parent.parent / "data" / "lotes_ejemplo.csv"


def _registro():
    r = RegistroLotes()
    r.registrar("L-001", date(2026, 11, 2), "A", 100, 2, 10.0)
    r.registrar("L-002", date(2026, 11, 3), "A", 300, 6, 10.0)
    r.registrar("L-003", date(2026, 11, 4), "B", 600, 24, 10.0)
    return r


def test_rf02_tasa_global_ponderada():
    assert tasa_global(_registro().historial()) == pytest.approx(3.2)


def test_rf04_resumen_por_producto():
    r = resumen_lotes(_registro().historial())
    assert r["lotes"] == 3 and r["producidas"] == 1000
    assert r["por_producto"]["A"] == {"lotes": 2, "tasa": 2.0}
    assert r["por_producto"]["B"]["tasa"] == 4.0


def test_rf04_tablero_muestra_tasa_y_conteo():
    t = tablero(_registro().historial())
    assert "Lotes: 3" in t and "3.2 %" in t


def test_rnf01_sin_lotes_falla():
    with pytest.raises(ValueError):
        tasa_global([])


def test_rnf03_csv_sintetico_versionado_carga_60_lotes():
    assert len(cargar_csv(CSV)) == 60
