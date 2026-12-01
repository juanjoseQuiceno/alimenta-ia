"""Interfaz de consola de ALIMENTA-IA: tablero, historial y alertas de IA (datos sintéticos)."""
from __future__ import annotations

import sys
from pathlib import Path

from .calidad import tablero
from .detector_ia import ADVERTENCIA, alertas
from .produccion import cargar_csv

CSV = Path(__file__).resolve().parent.parent / "data" / "lotes_ejemplo.csv"


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    producto = argv[0] if argv else None
    registro = cargar_csv(CSV)
    print(tablero(registro.historial(producto)))
    print("\n" + ADVERTENCIA)
    for a in alertas(CSV):
        print(f"  ALERTA lote {a['codigo']} ({a['producto']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
