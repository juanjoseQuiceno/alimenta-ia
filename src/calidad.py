"""Indicadores de producción y tablero (GH-02 · RF-02, RF-04)."""
from __future__ import annotations

from collections import defaultdict

from .produccion import Lote, tasa_defectos


def tasa_global(lotes: list[Lote]) -> float:
    """Tasa ponderada: total defectuosas / total producidas x 100."""
    if not lotes:
        raise ValueError("No hay lotes")
    return tasa_defectos(sum(l.producidas for l in lotes), sum(l.defectuosas for l in lotes))


def resumen_lotes(lotes: list[Lote]) -> dict:
    """Conteo de lotes, unidades y tasa de defectos global y por producto (RF-04)."""
    por_producto: dict[str, list[Lote]] = defaultdict(list)
    for l in lotes:
        por_producto[l.producto].append(l)
    return {
        "lotes": len(lotes),
        "producidas": sum(l.producidas for l in lotes),
        "defectuosas": sum(l.defectuosas for l in lotes),
        "tasa_global": round(tasa_global(lotes), 2) if lotes else None,
        "por_producto": {
            p: {"lotes": len(ls), "tasa": round(tasa_global(ls), 2)}
            for p, ls in sorted(por_producto.items())
        },
    }


def tablero(lotes: list[Lote]) -> str:
    """Texto del tablero: tasa de defectos y conteo de lotes."""
    r = resumen_lotes(lotes)
    lineas = [
        "=== Tablero ALIMENTA-IA (datos sintéticos) ===",
        f"Lotes: {r['lotes']} | Producidas: {r['producidas']} | Defectuosas: {r['defectuosas']}",
        f"Tasa de defectos global: {r['tasa_global']} %",
    ]
    for p, d in r["por_producto"].items():
        lineas.append(f"  - {p}: {d['lotes']} lotes, {d['tasa']} %")
    return "\n".join(lineas)
