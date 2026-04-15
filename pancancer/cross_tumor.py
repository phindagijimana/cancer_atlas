"""Pan-cancer style summaries (cross-lineage themes from the 2013 overview paper)."""

from __future__ import annotations

from collections import defaultdict

from pancancer.constants import PANCAN12_ORDER, all_project_ids, project_id
from pancancer.gdc import files_facet_buckets, top_mutated_genes_by_project


def pancan12_files_by_data_category() -> list[tuple[str, int]]:
    """File counts across all pancan12 projects, grouped by GDC ``data_category``."""
    filt: dict = {"op": "in", "content": {"field": "cases.project.project_id", "value": all_project_ids()}}
    return sorted(files_facet_buckets(filt, "data_category"), key=lambda x: -x[1])


def markdown_files_by_data_category() -> str:
    rows = pancan12_files_by_data_category()
    lines = [
        "| GDC data_category | File count |",
        "| --- | ---: |",
    ]
    for k, n in rows[:25]:
        lines.append(f"| {k} | {n} |")
    if len(rows) > 25:
        lines.append(f"| … | *{len(rows) - 25} more buckets* |")
    return "\n".join(lines) + "\n"


def gene_recurrence_in_top_mutated(top_n: int = 25, min_tumors: int = 3) -> list[tuple[str, int, list[str]]]:
    """Genes whose symbols appear in the top-``top_n`` mutated-gene list in multiple tumor types.

    This operationalizes the paper’s theme of **recurrent** alterations across lineages using
    GDC’s precomputed per-project rankings (not a substitute for rigorous driver statistics).
    """
    per_tumor: dict[str, set[str]] = {}
    for code in PANCAN12_ORDER:
        hits = top_mutated_genes_by_project(project_id(code), size=top_n)
        per_tumor[code] = {h["symbol"] for h in hits if h.get("symbol")}
    inv: dict[str, list[str]] = defaultdict(list)
    for code, syms in per_tumor.items():
        for s in syms:
            inv[s].append(code)
    out = [(g, len(codes), sorted(codes)) for g, codes in inv.items() if len(codes) >= min_tumors]
    out.sort(key=lambda x: (-x[1], x[0]))
    return out


def markdown_gene_recurrence(top_n: int = 25, min_tumors: int = 3) -> str:
    rows = gene_recurrence_in_top_mutated(top_n=top_n, min_tumors=min_tumors)
    lines = [
        f"| Gene | # tumor types (in top {top_n}) | Tumor codes |",
        "| --- | ---: | --- |",
    ]
    for sym, k, codes in rows[:60]:
        lines.append(f"| {sym} | {k} | {', '.join(codes)} |")
    if len(rows) > 60:
        lines.append(f"| … | | *{len(rows) - 60} more genes* |")
    return "\n".join(lines) + "\n"
