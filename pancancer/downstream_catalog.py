"""Catalog of major TCGA Pan-Cancer *downstream* analyses (beyond Weinstein overview).

Replication requires consortium methods (MutSigCV, GISTIC2, custom integrative clustering, etc.),
reference codebases, and often dbGaP-controlled raw data. This module records *what* each study is,
*where* public artifacts live, and how this repo relates (if at all).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

ImplementationNote = Literal[
    "in_repo_gdc_surrogate",
    "in_repo_report_only",
    "external_tool_required",
    "external_portal_only",
]


@dataclass(frozen=True)
class DownstreamAnalysis:
    key: str
    title: str
    journal: str
    year: int
    doi: str
    analysis_family: str
    reference_implementation: str
    public_data_hint: str
    implementation_note: ImplementationNote
    relation_to_repo: str


# Curated list (not exhaustive of every TCGA paper). Expand as needed.
DOWNSTREAM_ANALYSES: tuple[DownstreamAnalysis, ...] = (
    DownstreamAnalysis(
        key="weinstein_overview",
        title="The Cancer Genome Atlas Pan-Cancer analysis project",
        journal="Nature Genetics",
        year=2013,
        doi="10.1038/ng.2764",
        analysis_family="Program overview; cohort & coordination",
        reference_implementation="Synapse pancan12 (historical); GDC successor",
        public_data_hint="https://portal.gdc.cancer.gov — TCGA program",
        implementation_note="in_repo_report_only",
        relation_to_repo="`pancancer full-report`, constants, inventory.",
    ),
    DownstreamAnalysis(
        key="kandoth_smgs",
        title="Mutational landscape and significance across 12 major cancer types",
        journal="Nature",
        year=2013,
        doi="10.1038/nature12634",
        analysis_family="Significantly mutated genes (MutSig 2.0); pathway context",
        reference_implementation="Broad MutSig / MuSiC family; MC3 consensus calls",
        public_data_hint="GDC: MC3 MAF; annotated MAFs per project",
        implementation_note="external_tool_required",
        relation_to_repo="Not re-run; use GDC MC3 + MutSigCV for replication.",
    ),
    DownstreamAnalysis(
        key="lawrence_mutsigcv",
        title="Mutational heterogeneity in cancer and the search for new cancer-associated genes",
        journal="Nature",
        year=2013,
        doi="10.1038/nature12213",
        analysis_family="Per-gene significance with covariates (replication timing, expression)",
        reference_implementation="MutSigCV (Broad); successor tools in depmap portals",
        public_data_hint="Open MAFs + covariate tracks (replication timing, etc.)",
        implementation_note="external_tool_required",
        relation_to_repo="Not implemented; prerequisite for rigorous SMG lists.",
    ),
    DownstreamAnalysis(
        key="ciriello_oncosign",
        title="Emerging landscape of oncogenic signatures across human cancers",
        journal="Nature Genetics",
        year=2013,
        doi="10.1038/ng.2762",
        analysis_family="Selected functional events; mutual exclusivity / network modules (M/C classes)",
        reference_implementation="MEMo / OncoSign-related code (author labs)",
        public_data_hint="Author supplements; GDC for underlying calls",
        implementation_note="external_tool_required",
        relation_to_repo="Not implemented.",
    ),
    DownstreamAnalysis(
        key="zack_scna",
        title="Pan-cancer patterns of somatic copy number alteration",
        journal="Nature Genetics",
        year=2013,
        doi="10.1038/ng.2760",
        analysis_family="Focal/arm SCNA recurrence; WGD; allelic CN",
        reference_implementation="GISTIC2; ABSOLUTE / similar ABSOLUTE-based pipelines",
        public_data_hint="GDC: copy number segment / gene-level CN files",
        implementation_note="external_tool_required",
        relation_to_repo="Not implemented (requires GISTIC-scale pipeline).",
    ),
    DownstreamAnalysis(
        key="hoadley_cell2014",
        title="Multiplatform analysis of 12 cancer types reveals molecular classification within and across tissues of origin",
        journal="Cell",
        year=2014,
        doi="10.1016/j.cell.2014.06.049",
        analysis_family="Integrative clustering (mRNA, miRNA, methylation, CNV, RPPA)",
        reference_implementation="iCluster+ / TCGA GDAC clustering pipelines",
        public_data_hint="GDC multi-omic tables; Broad Firehose legacy tarballs",
        implementation_note="external_tool_required",
        relation_to_repo="Not implemented.",
    ),
    DownstreamAnalysis(
        key="akbani_proteome",
        title="A pan-cancer proteomic perspective on The Cancer Genome Atlas",
        journal="Nature Communications",
        year=2014,
        doi="10.1038/ncomms4887",
        analysis_family="RPPA pathway clustering; mRNA–protein discordance",
        reference_implementation="RBN normalization (paper); RPPA feature tables",
        public_data_hint="GDC: Protein Expression Quantification (RPPA-derived)",
        implementation_note="in_repo_gdc_surrogate",
        relation_to_repo="Inventory/manifest can locate RPPA files; no RBN reimplementation.",
    ),
    DownstreamAnalysis(
        key="hamilton_mirna",
        title="Identification of a pan-cancer oncogenic microRNA superfamily anchored by a central core seed motif",
        journal="Nature Communications",
        year=2013,
        doi="10.1038/ncomms3730",
        analysis_family="miRNA–target integration; superfamily cotargeting",
        reference_implementation="AGO-CLIP integration + TCGA miRNA expression",
        public_data_hint="GDC miRNA quantification; external CLIP resources",
        implementation_note="external_tool_required",
        relation_to_repo="Not implemented.",
    ),
    DownstreamAnalysis(
        key="weisenberger_methylation",
        title="Characterizing DNA methylation alterations from The Cancer Genome Atlas",
        journal="J Clin Invest",
        year=2013,
        doi="10.1172/JCI69740",
        analysis_family="Methylation landscapes; relation to CIMP / genetics",
        reference_implementation="TCGA methylation preprocessing pipelines",
        public_data_hint="GDC: Methylation Beta Value files",
        implementation_note="in_repo_gdc_surrogate",
        relation_to_repo="Manifest/inventory only; no CIMP caller in repo.",
    ),
    DownstreamAnalysis(
        key="mc3_consortium",
        title="Scalable Open Science Approach for Mutation Calling of Tumor Exomes Using Multiple Genomic Pipelines (MC3)",
        journal="Cell Systems",
        year=2018,
        doi="10.1016/j.cels.2018.03.002",
        analysis_family="Consensus somatic variant calls across TCGA",
        reference_implementation="OpenGenomics/mc3; GDC harmonized MAFs",
        public_data_hint="https://gdc.cancer.gov/about-data/publications/mc3-2017 — GDC MC3",
        implementation_note="external_portal_only",
        relation_to_repo="Use GDC Data Transfer Tool / manifests; not recomputed here.",
    ),
    DownstreamAnalysis(
        key="pcawg",
        title="Pan-Cancer Analysis of Whole Genomes (PCAWG / ICGC TCGA)",
        journal="Nature / Nature portfolio (2019–2020 series)",
        year=2020,
        doi="10.1038/s41586-020-1969-6",
        analysis_family="WGS pan-cancer (distinct program scale from pancan12 exome stack)",
        reference_implementation="PCAWG dockers / ICGC ARGO",
        public_data_hint="https://dcc.icgc.org / PCAWG controlled access",
        implementation_note="external_tool_required",
        relation_to_repo="Out of scope for pancan12-focused tooling.",
    ),
)


def catalog_markdown_table() -> str:
    lines = [
        "| Key | Year | Analysis | DOI | This repo |",
        "| --- | ---: | --- | --- | --- |",
    ]
    for e in DOWNSTREAM_ANALYSES:
        lines.append(
            f"| {e.key} | {e.year} | {e.analysis_family} | [{e.doi}](https://doi.org/{e.doi}) | {e.relation_to_repo} |"
        )
    return "\n".join(lines) + "\n"


def catalog_detail_markdown() -> str:
    blocks: list[str] = ["# Pan-Cancer downstream analysis catalog\n"]
    for e in DOWNSTREAM_ANALYSES:
        blocks.append(f"## {e.key}\n")
        blocks.append(f"- **Title:** {e.title}\n- **Venue:** *{e.journal}* ({e.year})\n- **DOI:** https://doi.org/{e.doi}\n")
        blocks.append(f"- **Methods family:** {e.analysis_family}\n")
        blocks.append(f"- **Reference tooling:** {e.reference_implementation}\n")
        blocks.append(f"- **Public data:** {e.public_data_hint}\n")
        blocks.append(f"- **Implementation status:** `{e.implementation_note}`\n")
        blocks.append(f"- **This repository:** {e.relation_to_repo}\n")
    blocks.append(
        "\n---\n\n**Scope.** Reproducing every analysis requires rerunning published pipelines on "
        "harmonized inputs (often dbGaP-controlled). This catalog is for *traceability* and *planning*; "
        "it is not an automated re-execution of the consortium.\n"
    )
    return "\n".join(blocks)
