"""Registro de lotes de producción (GH-01 · RF-01, RF-02, RF-03 · RNF-01)."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path


def tasa_defectos(producidas: int, defectuosas: int) -> float:
    """Porcentaje de unidades defectuosas = defectuosas / producidas x 100."""
    if producidas <= 0 or defectuosas < 0 or defectuosas > producidas:
        raise ValueError("Cantidades inválidas")
    return 100 * defectuosas / producidas


@dataclass(frozen=True)
class Lote:
    codigo: str
    fecha: date
    producto: str
    producidas: int
    defectuosas: int
    temperatura: float

    @property
    def tasa(self) -> float:
        return tasa_defectos(self.producidas, self.defectuosas)


def validar_lote(producidas: int, defectuosas: int) -> float:
    """Valida cantidades (RNF-01) y devuelve la tasa de defectos; lanza ValueError si son inválidas."""
    return tasa_defectos(producidas, defectuosas)


class RegistroLotes:
    """Registro en memoria con identificador único por lote (RF-01)."""

    def __init__(self) -> None:
        self._lotes: dict[str, Lote] = {}

    def registrar(self, codigo: str, fecha: date, producto: str,
                  producidas: int, defectuosas: int, temperatura: float) -> Lote:
        codigo = codigo.strip()
        producto = producto.strip()
        if not codigo or not producto:
            raise ValueError("Código y producto son obligatorios")
        if codigo in self._lotes:
            raise ValueError(f"Lote duplicado: {codigo}")
        validar_lote(producidas, defectuosas)
        lote = Lote(codigo, fecha, producto, producidas, defectuosas, temperatura)
        self._lotes[codigo] = lote
        return lote

    def historial(self, producto: str | None = None) -> list[Lote]:
        """Historial ordenado por fecha; filtra por producto si se indica (RF-03)."""
        lotes = sorted(self._lotes.values(), key=lambda l: (l.fecha, l.codigo))
        if producto is not None:
            lotes = [l for l in lotes if l.producto.casefold() == producto.strip().casefold()]
        return lotes

    def __len__(self) -> int:
        return len(self._lotes)


def cargar_csv(ruta: str | Path) -> RegistroLotes:
    """Carga lotes desde un CSV sintético; cada fila pasa por las mismas validaciones."""
    registro = RegistroLotes()
    with open(ruta, newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            registro.registrar(
                fila["codigo"], date.fromisoformat(fila["fecha"]), fila["producto"],
                int(fila["producidas"]), int(fila["defectuosas"]), float(fila["temperatura"]),
            )
    return registro
