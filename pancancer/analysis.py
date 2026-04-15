"""Cross-tumor somatic-mutation summaries (Pan-Cancer 'driver landscape' theme, via GDC API)."""

from __future__ import annotations

import json

from pancancer.constants import PANCAN12_ORDER, pancan12_project_filter, project_id
from pancancer.gdc import mutated_cases_by_project, top_mutated_genes_by_project


def pancan12_mutated_case_counts() -> dict[str, int]:
    """Cases with simple somatic mutation (SSM) data per project."""
    return mutated_cases_by_project(pancan12_project_filter())


def pancan12_top_genes_table(top_n: int = 15) -> str:
    """Markdown table: each row is a tumor; columns are top-N gene symbols."""
    columns: list[list[str]] = []
    header = ["Tumor"] + [f"rank{i+1}" for i in range(top_n)]
    lines = [
        "| " + " | ".join(header) + " |",
        "| " + " | ".join(["---"] * len(header)) + " |",
    ]
    for code in PANCAN12_ORDER:
        pid = project_id(code)
        genes = top_mutated_genes_by_project(pid, size=top_n)
        syms = [g.get("symbol", g.get("gene_id", "?")) for g in genes]
        while len(syms) < top_n:
            syms.append("")
        lines.append("| " + " | ".join([code] + syms[:top_n]) + " |")
    return "\n".join(lines) + "\n"


def pancan12_top_genes_json(top_n: int = 15) -> str:
    out: dict[str, list[dict]] = {}
    for code in PANCAN12_ORDER:
        pid = project_id(code)
        out[code] = top_mutated_genes_by_project(pid, size=top_n)
    return json.dumps(out, indent=2) + "\n"
