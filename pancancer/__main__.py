"""CLI entry: python -m pancancer"""

from __future__ import annotations

import argparse
import sys

from pancancer import analysis, cross_tumor, inventory, report
from pancancer.downstream_catalog import catalog_detail_markdown, catalog_markdown_table
from pancancer.constants import (
    BOX1_TCGA_MISSION,
    BOX3_RESEARCH_QUESTIONS,
    FIGURE2_MERMAID,
    PANCAN12_ORDER,
    WORKFLOW_NODES,
    paper_summary_lines,
    project_id,
)
from pancancer.manifest import write_manifest_for_platform
from pancancer.platforms import PANCAN_PLATFORMS
from pancancer import checks as health_checks
from pancancer.server import serve as serve_http


def _cmd_paper_info(_: argparse.Namespace) -> None:
    for line in paper_summary_lines():
        print(line)
    print("\nBox 1 — TCGA mission (summary):")
    for line in BOX1_TCGA_MISSION:
        print(f"  - {line}")
    print("\nFigure 2 (Mermaid sketch):")
    print(FIGURE2_MERMAID.rstrip())
    print("\nFigure 2 workflow nodes (manuscript):")
    for n in WORKFLOW_NODES:
        print(f"  - {n}")
    print("\nBox 3 — example follow-on questions:")
    for q in BOX3_RESEARCH_QUESTIONS:
        print(f"  - {q}")


def _cmd_inventory(args: argparse.Namespace) -> None:
    rows = inventory.build_gdc_inventory_rows()
    if args.format == "markdown":
        sys.stdout.write(inventory.inventory_markdown_table(rows))
    else:
        sys.stdout.write(inventory.inventory_tsv(rows))
    if args.with_paper_table:
        sys.stdout.write("\n## 2013 manuscript Table 1 (tumor samples, historical)\n\n")
        sys.stdout.write(inventory.paper_table_markdown())


def _cmd_analysis_counts(_: argparse.Namespace) -> None:
    counts = analysis.pancan12_mutated_case_counts()
    for code in PANCAN12_ORDER:
        pid = project_id(code)
        print(f"{code}\t{counts.get(pid, 0)}")


def _cmd_analysis_top_genes(args: argparse.Namespace) -> None:
    if args.format == "json":
        sys.stdout.write(analysis.pancan12_top_genes_json(top_n=args.top_n))
    else:
        sys.stdout.write(analysis.pancan12_top_genes_table(top_n=args.top_n))


def _cmd_manifest(args: argparse.Namespace) -> None:
    access = None if args.access == "any" else args.access
    n = write_manifest_for_platform(args.tumor, args.platform, args.output, access=access)
    print(f"Wrote {n} file UUIDs to {args.output}", file=sys.stderr)


def _cmd_analysis_recurrent(args: argparse.Namespace) -> None:
    sys.stdout.write(cross_tumor.markdown_gene_recurrence(top_n=args.top_n, min_tumors=args.min_tumors))


def _cmd_program_catalog(args: argparse.Namespace) -> None:
    if args.detail:
        sys.stdout.write(catalog_detail_markdown())
    else:
        sys.stdout.write(catalog_markdown_table())


def _cmd_checks(args: argparse.Namespace) -> None:
    code = health_checks.run_all_checks(quick=args.quick, json_out=args.json_out)
    raise SystemExit(code)


def _cmd_serve(args: argparse.Namespace) -> None:
    serve_http(host=args.host, port=args.port)


def _cmd_full_report(args: argparse.Namespace) -> None:
    text = report.build_full_report(
        include_live_inventory=not args.skip_inventory,
        top_n_genes=args.top_n_genes,
        recurrence_min_tumors=args.min_tumors,
    )
    if args.output == "-":
        sys.stdout.write(text)
    else:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Wrote {args.output}", file=sys.stderr)


def main() -> None:
    ap = argparse.ArgumentParser(prog="pancancer", description="TCGA Pan-Cancer (2013 paper) helpers via NCI GDC.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_info = sub.add_parser("paper-info", help="Print manuscript metadata (Boxes/Figure 2 themes).")
    p_info.set_defaults(func=_cmd_paper_info)

    p_inv = sub.add_parser("inventory", help="GDC case availability matrix (~Table 1).")
    p_inv.add_argument("--format", choices=("markdown", "tsv"), default="markdown")
    p_inv.add_argument("--with-paper-table", action="store_true", help="Append static 2013 Table 1.")
    p_inv.set_defaults(func=_cmd_inventory)

    p_ac = sub.add_parser("analysis-ssm-counts", help="Cases with SSM data per tumor (GDC analysis endpoint).")
    p_ac.set_defaults(func=_cmd_analysis_counts)

    p_tg = sub.add_parser("analysis-top-genes", help="Top mutated genes per tumor (GDC precomputed).")
    p_tg.add_argument("--top-n", type=int, default=15)
    p_tg.add_argument("--format", choices=("markdown", "json"), default="markdown")
    p_tg.set_defaults(func=_cmd_analysis_top_genes)

    keys = [p.key for p in PANCAN_PLATFORMS]
    p_m = sub.add_parser("manifest", help="Write UUID manifest for gdc-client (one platform × one tumor).")
    p_m.add_argument("--tumor", required=True, help="Tumor code, e.g. BRCA, LUAD")
    p_m.add_argument("--platform", required=True, choices=keys)
    p_m.add_argument("--output", required=True, help="Output path (one UUID per line).")
    p_m.add_argument(
        "--access",
        default="any",
        choices=("any", "open", "controlled"),
        help="File access tier; default 'any' (no filter). MAFs are usually controlled.",
    )
    p_m.set_defaults(func=_cmd_manifest)

    p_rec = sub.add_parser(
        "analysis-recurrent-genes",
        help="Genes recurring across tumors' top-mutated lists (pan-cancer heuristic).",
    )
    p_rec.add_argument("--top-n", type=int, default=25)
    p_rec.add_argument("--min-tumors", type=int, default=3)
    p_rec.set_defaults(func=_cmd_analysis_recurrent)

    p_fr = sub.add_parser(
        "full-report",
        help="Write one Markdown file: paper structure + live GDC tables (full orchestration).",
    )
    p_fr.add_argument(
        "-o",
        "--output",
        default="pancan12_full_report.md",
        help="Output path, or '-' for stdout.",
    )
    p_fr.add_argument(
        "--skip-inventory",
        action="store_true",
        help="Omit live Table-1 analog (saves many API calls).",
    )
    p_fr.add_argument("--top-n-genes", type=int, default=20)
    p_fr.add_argument("--min-tumors", type=int, default=3)
    p_fr.set_defaults(func=_cmd_full_report)

    p_pc = sub.add_parser(
        "program-catalog",
        help="Pan-Cancer downstream papers & programs (DOIs, tools); replication is external.",
    )
    p_pc.add_argument("--detail", action="store_true", help="Per-entry narrative (long).")
    p_pc.set_defaults(func=_cmd_program_catalog)

    p_chk = sub.add_parser("checks", help="Verify imports and GDC reachability (exit 1 on failure).")
    p_chk.add_argument("--quick", action="store_true", help="Local imports only (no network).")
    p_chk.add_argument("--json", action="store_true", dest="json_out", help="Machine-readable output.")
    p_chk.set_defaults(func=_cmd_checks)

    p_sv = sub.add_parser("serve", help="Run local HTTP service (health /ready /paper).")
    p_sv.add_argument("--host", default="127.0.0.1")
    p_sv.add_argument("--port", type=int, default=8765)
    p_sv.set_defaults(func=_cmd_serve)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
