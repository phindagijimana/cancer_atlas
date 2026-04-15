"""GDC filter definitions for the six assay layers described in Weinstein et al. (2013) Table 1.

These are *modern GDC proxies* for the 2012 TCGA assay stack (RPPA, methylation arrays,
SNP6 CNV, exome mutation summaries, miRNA-seq, RNA expression). They are not byte-for-byte
equivalent to the historical pancan12 freeze.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class PlatformSpec:
    """Human label from the paper plus a GDC case-centric filter fragment."""

    key: str
    paper_name: str
    case_filter: dict[str, Any]


# Order matches Table 1 columns in the manuscript (RPPA … Expression).
PANCAN_PLATFORMS: tuple[PlatformSpec, ...] = (
    PlatformSpec(
        "rppa",
        "RPPA",
        {"op": "in", "content": {"field": "files.data_type", "value": ["Protein Expression Quantification"]}},
    ),
    PlatformSpec(
        "methylation",
        "DNA Methylation",
        {"op": "in", "content": {"field": "files.data_type", "value": ["Methylation Beta Value"]}},
    ),
    PlatformSpec(
        "copy_number",
        "Copy Number",
        {"op": "in", "content": {"field": "files.data_category", "value": ["copy number variation"]}},
    ),
    PlatformSpec(
        "mutation",
        "Mutation (exome / MAF)",
        {"op": "in", "content": {"field": "files.data_type", "value": ["Annotated Somatic Mutation"]}},
    ),
    PlatformSpec(
        "mirna",
        "miRNA",
        {"op": "in", "content": {"field": "files.data_type", "value": ["miRNA Expression Quantification"]}},
    ),
    PlatformSpec(
        "expression",
        "Expression",
        {"op": "in", "content": {"field": "files.data_type", "value": ["Gene Expression Quantification"]}},
    ),
)


def platform_by_key(key: str) -> PlatformSpec:
    for p in PANCAN_PLATFORMS:
        if p.key == key:
            return p
    raise KeyError(f"Unknown platform {key!r}; expected one of {[p.key for p in PANCAN_PLATFORMS]}")
