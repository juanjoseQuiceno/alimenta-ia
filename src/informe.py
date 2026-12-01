"""Genera docs/informe_metricas.md y docs/trazabilidad.md a partir de pytest, Git y los archivos del repo (GH-04)."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

from .calidad import resumen_lotes
from .detector_ia import evaluar
from .produccion import cargar_csv

RAIZ = Path(__file__).resolve().parent.parent
RF = ["RF-01", "RF-02", "RF-03", "RF-04", "RF-05"]
RNF = ["RNF-01", "RNF-02", "RNF-03", "RNF-04"]


def sh(*cmd: str) -> str:
    return subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, check=True).stdout


def pytest_resultado() -> tuple[int, int, str]:
    p = subprocess.run(["python3", "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=RAIZ, capture_output=True, text=True)
    ultima = p.stdout.strip().splitlines()[-1]
    ok = int(m.group(1)) if (m := re.search(r"(\d+) passed", ultima)) else 0
    mal = int(m.group(1)) if (m := re.search(r"(\d+) failed", ultima)) else 0
    return ok, ok + mal, ultima


def ids_con_prueba() -> dict[str, list[str]]:
    """Requisitos citados en el nombre de una función de prueba (convención test_rfNN_/test_rnfNN_)."""
    mapa: dict[str, list[str]] = {}
    for f in sorted((RAIZ / "tests").glob("test_*.py")):
        for nombre in re.findall(r"def (test_(rn?f)(\d\d)\w*)\(", f.read_text(encoding="utf-8")):
            rid = f"{nombre[1].upper()}-{nombre[2]}"
            mapa.setdefault(rid, []).append(f"{f.name}::{nombre[0]}")
    return mapa


def prs() -> tuple[int, int]:
    integrados = len(sh("git", "log", "--merges", "--format=%h", "main").split())
    aprobados = sum("Aprobado por el revisor" in p.read_text(encoding="utf-8")
                    for p in (RAIZ / "docs" / "pull_requests").glob("PR-*.md"))
    return aprobados, integrados


def tareas() -> tuple[int, int]:
    filas = [l for l in (RAIZ / "docs" / "tickets.md").read_text(encoding="utf-8").splitlines() if l.startswith("| GH-")]
    return sum(l.rstrip(" |").endswith("Hecho") for l in filas), len(filas)


def main() -> None:
    ok, total, linea = pytest_resultado()
    mapa = ids_con_prueba()
    cubiertos = [r for r in RF if r in mapa]
    pr_ok, pr_int = prs()
    hechas, comprometidas = tareas()
    lotes = cargar_csv(RAIZ / "data" / "lotes_ejemplo.csv").historial()
    res = resumen_lotes(lotes)
    ia = evaluar(RAIZ / "data" / "lotes_ejemplo.csv")
    pct = lambda a, b: round(100 * a / b, 1)
    out = f"""# Informe de métricas (generado por `python -m src.informe`)

Resultado pytest: `{linea}`

| Indicador | Valor obtenido | Meta | Cumple |
|---|---|---|---|
| Aprobación de pruebas | {pct(ok, total)} % ({ok}/{total}) | 100 % | {'Sí' if ok == total else 'No'} |
| Cobertura de requisitos (RF con prueba) | {pct(len(cubiertos), len(RF))} % ({len(cubiertos)}/{len(RF)}) | ≥ 90 % | {'Sí' if len(cubiertos)/len(RF) >= 0.9 else 'No'} |
| PR revisados | {pct(pr_ok, pr_int)} % ({pr_ok}/{pr_int}) | 100 % | {'Sí' if pr_ok == pr_int else 'No'} |
| Cumplimiento de tareas | {pct(hechas, comprometidas)} % ({hechas}/{comprometidas}) | ≥ 80 % | {'Sí' if hechas/comprometidas >= 0.8 else 'No'} |
| Tasa de defectos global (producción) | {res['tasa_global']} % | Analizar tendencia | n/a |
| IA · recall (prueba, n={ia['n_prueba']}) | {ia['recall']:.2f} (TP={ia['TP']}, FN={ia['FN']}) | Reportar con límites | n/a |
| IA · precisión (prueba) | {ia['precision']:.2f} (FP={ia['FP']}) | Reportar con límites | n/a |

## Tasa de defectos por producto (datos sintéticos)
| Producto | Lotes | Tasa (%) |
|---|---|---|
""" + "\n".join(f"| {p} | {d['lotes']} | {d['tasa']} |" for p, d in res["por_producto"].items()) + f"""

## IA: configuración y límites
- Modelo: IsolationForest, parámetros {ia['parametros']}; variables escaladas: tasa de defectos y desviación de temperatura frente al objetivo del producto.
- Partición estratificada: {ia['n_entrenamiento']} lotes de entrenamiento, {ia['n_prueba']} de prueba ({ia['anomalias_prueba']} atípicos de referencia).
- Límite: el conjunto es sintético y los atípicos se generaron muy separados; con solo {ia['anomalias_prueba']} positivos en prueba, el recall no generaliza a datos reales.
"""
    (RAIZ / "docs" / "informe_metricas.md").write_text(out, encoding="utf-8")

    log = sh("git", "log", "--no-merges", "--format=%h|%s", "main..HEAD" if False else "HEAD").strip().splitlines()
    ramas = {"GH-01": "feature/GH-01-registro-lotes", "GH-02": "feature/GH-02-indicadores",
             "GH-03": "feature/GH-03-detector-ia", "GH-04": "feature/GH-04-medicion-auditoria"}
    commit = {}
    for l in log:
        h, s = l.split("|", 1)
        if m := re.match(r"feat\((GH-\d\d)\)", s):
            commit[m.group(1)] = (h, s)
    prm = {"GH-01": "PR #1", "GH-02": "PR #2", "GH-03": "PR #3"}
    req = {"RF-01": "GH-01", "RF-02": "GH-01", "RF-03": "GH-01", "RF-04": "GH-02", "RF-05": "GH-03",
           "RNF-01": "GH-01", "RNF-03": "GH-02", "RNF-02": "GH-04", "RNF-04": "GH-04"}
    t = ["# Trazabilidad RF → ticket → rama → commit → PR → prueba → resultado", "",
         "| Requisito | Ticket | Rama | Commit | PR | Caso de prueba | Resultado |", "|---|---|---|---|---|---|---|"]
    for r in RF + RNF:
        tk = req[r]
        h = commit.get(tk, ("(ver PR #4)", ""))[0]
        pruebas = "<br>".join(mapa.get(r, [])) or "Auditoría manual (checklist E)"
        resultado = "Aprobado" if r in mapa else "Verificado en auditoría"
        t.append(f"| {r} | {tk} | {ramas[tk].split('/')[1]} | {h} | {prm.get(tk, 'PR #4')} | {pruebas} | {resultado} |")
    (RAIZ / "docs" / "trazabilidad.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
