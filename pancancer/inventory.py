"""Pan-Cancer assay availability matrix (Table 1 analog) via GDC."""

from __future__ import annotations

from pancancer.constants import (
    PANCAN12_ORDER,
    PANCAN12_TABLE1_PAPER,
    PANCAN12_TABLE1_PAPER_TOTALS,
    project_id,
)
from pancancer.gdc import and_filter, count_cases
from pancancer.platforms import PANCAN_PLATFORMS


def _project_filter(code: str) -> dict:
    return {"op": "in", "content": {"field": "project.project_id", "value": [project_id(code)]}}


def build_gdc_inventory_rows() -> list[dict[str, int | str]]:
    rows: list[dict[str, int | str]] = []
    totals: dict[str, int] = {p.key: 0 for p in PANCAN_PLATFORMS}
    total_cases = 0
    for code in PANCAN12_ORDER:
        row: dict[str, int | str] = {"Tumor": code, "Cases": count_cases(_project_filter(code))}
        total_cases += int(row["Cases"])
        for p in PANCAN_PLATFORMS:
            n = count_cases(and_filter(_project_filter(code), p.case_filter))
            row[p.key] = n
            totals[p.key] += n
        rows.append(row)
    sum_row: dict[str, int | str] = {"Tumor": "Total", "Cases": total_cases}
    for p in PANCAN_PLATFORMS:
        sum_row[p.key] = totals[p.key]
    rows.append(sum_row)
    return rows


def inventory_markdown_table(rows: list[dict[str, int | str]]) -> str:
    cols = ["Tumor", "Cases"] + [p.key for p in PANCAN_PLATFORMS]
    lines = [
        "| " + " | ".join(cols) + " |",
        "| " + " | ".join(["---"] * len(cols)) + " |",
    ]
    for r in rows:
        lines.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    return "\n".join(lines) + "\n"


def inventory_tsv(rows: list[dict[str, int | str]]) -> str:
    import csv
    import io

    cols = ["Tumor", "Cases"] + [p.key for p in PANCAN_PLATFORMS]
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, delimiter="\t")
    w.writeheader()
    for r in rows:
        w.writerow({c: r.get(c, "") for c in cols})
    return buf.getvalue()


def paper_table_markdown() -> str:
    """Static 2013 Table 1 (tumor samples), for side-by-side comparison."""
    cols = ["Tumor"] + [p.key for p in PANCAN_PLATFORMS]
    lines = [
        "| " + " | ".join(cols) + " |",
        "| " + " | ".join(["---"] * len(cols)) + " |",
    ]
    for code in PANCAN12_ORDER:
        d = PANCAN12_TABLE1_PAPER[code]
        vals = [code] + ["" if d[p.key] is None else str(d[p.key]) for p in PANCAN_PLATFORMS]
        lines.append("| " + " | ".join(vals) + " |")
    tot_vals = ["Total"] + [str(PANCAN12_TABLE1_PAPER_TOTALS[p.key]) for p in PANCAN_PLATFORMS]
    lines.append("| " + " | ".join(tot_vals) + " |")
    return "\n".join(lines) + "\n"
