"""El manifiesto portal.yaml debe decir la verdad sobre el código: versión, endpoints y códigos compartidos."""

import re
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
RAIZ = Path(__file__).resolve().parent.parent
M = yaml.safe_load((RAIZ / "portal.yaml").read_text(encoding="utf-8"))


def _version(archivo: str, patron: str) -> str:
    return (
        re.search(patron, (RAIZ / archivo).read_text(encoding="utf-8"), re.M).group(1).strip("\"'")
    )


def test_version_igual_en_todas_partes():
    v = _version("pyproject.toml", r'^version\s*=\s*"([^"]+)"')
    assert M["version"] == v == _version("CITATION.cff", r"^version:\s*(\S+)")
    assert f"## [{v}]" in (RAIZ / "CHANGELOG.md").read_text(encoding="utf-8")


def test_endpoints_y_version_de_la_api():
    from src.api.main import app

    rutas = set(app.openapi()["paths"])
    declarados = {e["ruta"] for e in M["interfaces"]["api"]["endpoints"]}
    assert declarados == rutas
    assert app.version == M["interfaces"]["api"]["version_api"]


def test_codigos_compartidos_existen():
    from src.acquisition.sipa_scraper import ESPECIE_SIPA_MAP

    for rel in M["relaciones"]:
        assert set(rel["codigos"]) <= set(ESPECIE_SIPA_MAP)
