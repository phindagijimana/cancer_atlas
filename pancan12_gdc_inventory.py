#!/usr/bin/env python3
"""Backward-compatible wrapper; prefer: python -m pancancer inventory"""

from __future__ import annotations

import argparse
import sys

from pancancer import inventory


def main() -> None:
    ap = argparse.ArgumentParser(description="Pan-Cancer 12 tumor GDC case availability table (approx. Table 1).")
    ap.add_argument("--format", choices=("markdown", "tsv"), default="markdown")
    ap.add_argument("--with-paper-table", action="store_true")
    args = ap.parse_args()
    rows = inventory.build_gdc_inventory_rows()
    if args.format == "tsv":
        sys.stdout.write(inventory.inventory_tsv(rows))
    else:
        sys.stdout.write(inventory.inventory_markdown_table(rows))
    if args.with_paper_table:
        sys.stdout.write("\n## 2013 manuscript Table 1 (tumor samples, historical)\n\n")
        sys.stdout.write(inventory.paper_table_markdown())


if __name__ == "__main__":
    main()
