from datetime import date

import pytest

from src.produccion import RegistroLotes, tasa_defectos, validar_lote


def test_rf02_caso_normal():
    assert tasa_defectos(200, 6) == 3.0


def test_rnf01_cero_producidas():
    with pytest.raises(ValueError):
        tasa_defectos(0, 0)


def test_rnf01_negativos():
    with pytest.raises(ValueError):
        tasa_defectos(100, -1)
    with pytest.raises(ValueError):
        tasa_defectos(-100, 0)


def test_rnf01_defectuosas_mayores_que_producidas():
    with pytest.raises(ValueError):
        validar_lote(10, 11)


def test_rf01_registra_lote_y_rechaza_duplicado():
    r = RegistroLotes()
    r.registrar("L-001", date(2026, 11, 2), "Yogur natural", 1000, 20, 43.0)
    assert len(r) == 1
    with pytest.raises(ValueError):
        r.registrar("L-001", date(2026, 11, 3), "Yogur natural", 900, 10, 43.0)


def test_rf01_exige_codigo_y_producto():
    r = RegistroLotes()
    with pytest.raises(ValueError):
        r.registrar(" ", date(2026, 11, 2), "Pan tajado", 100, 1, 190.0)


def test_rf03_filtra_historial_por_producto():
    r = RegistroLotes()
    r.registrar("L-002", date(2026, 11, 3), "Pan tajado", 500, 5, 190.0)
    r.registrar("L-001", date(2026, 11, 2), "Yogur natural", 1000, 20, 43.0)
    assert [l.codigo for l in r.historial()] == ["L-001", "L-002"]
    assert [l.codigo for l in r.historial("pan tajado")] == ["L-002"]
