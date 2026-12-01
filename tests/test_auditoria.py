"""Pruebas de auditoría de configuración (RNF-02, RNF-03, RNF-04)."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PATRON_SECRETO = re.compile(r"(password|passwd|secret|token|api[_-]?key)\s*[=:]\s*['\"]?\w{6,}", re.I)


def _versionados():
    for p in RAIZ.rglob("*"):
        if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts and p.suffix in {".py", ".md", ".csv", ".txt"}:
            yield p


def test_rnf04_sin_secretos_en_archivos_versionados():
    hallazgos = [p.name for p in _versionados() if p.name != "test_auditoria.py" and PATRON_SECRETO.search(p.read_text(encoding="utf-8"))]
    assert hallazgos == []


def test_rnf04_gitignore_excluye_env_y_llaves():
    g = (RAIZ / ".gitignore").read_text(encoding="utf-8")
    assert ".env" in g and "*.key" in g


def test_rnf02_cada_pr_tiene_ticket_y_evidencia_de_pruebas():
    prs = sorted((RAIZ / "docs" / "pull_requests").glob("PR-*.md"))
    assert len(prs) >= 3
    for p in prs:
        t = p.read_text(encoding="utf-8")
        assert re.search(r"\*\*Ticket:\*\* GH-\d\d", t) and "pytest" in t


def test_rnf03_dependencias_y_datos_versionados():
    assert (RAIZ / "requirements.txt").exists() and (RAIZ / "data" / "lotes_ejemplo.csv").exists()
