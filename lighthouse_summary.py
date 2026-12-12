"""Extrae métricas de rendimiento y accesibilidad del reporte Lighthouse (audit.html).

Lee el HTML del reporte Lighthouse generado para seonet.com.ar y devuelve un
resumen con los scores de cada categoría y las oportunidades de mejora
detectadas, para priorizar optimizaciones de rendimiento y accesibilidad.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


def extraer_scores(html: str) -> dict[str, int]:
    """Extrae los scores de cada categoría del reporte Lighthouse."""
    scores: dict[str, int] = {}
    for m in re.finditer(
        r'"category":"([^"]+)".*?"score":(\d+)', html, re.DOTALL
    ):
        categoria, valor = m.group(1), int(m.group(2))
        scores[categoria] = valor
    return scores


def extraer_oportunidades(html: str) -> list[dict]:
    """Extrae las oportunidades de mejora (audits con score < 1)."""
    oportunidades: list[dict] = []
    for m in re.finditer(
        r'"id":"([^"]+)".*?"title":"([^"]+)".*?"score":([0-9.]+)',
        html,
        re.DOTALL,
    ):
        audit_id, titulo, score = m.group(1), m.group(2), float(m.group(3))
        if score < 1:
            oportunidades.append(
                {"id": audit_id, "titulo": titulo, "score": score}
            )
    return oportunidades


def generar_resumen(html: str) -> dict:
    return {
        "scores": extraer_scores(html),
        "oportunidades": extraer_oportunidades(html),
    }


def main() -> int:
    ruta = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("audit.html")
    if not ruta.exists():
        print(f"No se encontro el archivo: {ruta}", file=sys.stderr)
        return 1
    html = ruta.read_text(encoding="utf-8")
    resumen = generar_resumen(html)
    print(json.dumps(resumen, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
