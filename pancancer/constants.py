"""Constants from Weinstein et al., Nat Genet 2013 (TCGA Pan-Cancer overview).

Includes the twelve tumor types, historical Table 1 sample counts, Box 2 coordination
metadata, and high-level research prompts from Box 3. Numeric Table 1 values are
transcribed from the NIH author-manuscript PDF; the LAML “Expression” column was not
present on the extracted table row in that PDF and is recorded as None.
"""

from __future__ import annotations

from typing import Any

# Order matches Table 1 in Weinstein et al. (Nat Genet 2013).
PANCAN12_ORDER: list[str] = [
    "LUSC",
    "READ",
    "GBM",
    "LAML",
    "HNSC",
    "BLCA",
    "KIRC",
    "UCEC",
    "LUAD",
    "OV",
    "BRCA",
    "COAD",
]

_TCGA_PROJECT = {code: f"TCGA-{code}" for code in PANCAN12_ORDER}

# --- Paper metadata (Box 2) ---
PAPER_DOI = "10.1038/ng.2764"
PAPER_JOURNAL = "Nature Genetics"
PAPER_YEAR = 2013
PANCAN_KICKOFF_MEETING = "2012-10-26/27 Santa Cruz, CA"
DATA_FREEZE_DATE = "2012-12-21"  # pancan12 freeze in manuscript
SYNAPSE_PANCAN12_DOI = "10.7303/syn300013"
SYNAPSE_PANCAN12_NOTE = "https://www.synapse.org/#!Synapse:syn300013 (historical; may redirect)"

# Manuscript narrative: 5,074 tumor samples; 4,705 (93%) with core classes assayed.
PAPER_TOTAL_TUMOR_SAMPLES = 5074
PAPER_CORE_COHORT_N = 4705
PAPER_CORE_FRACTION = 0.93

# TCGA portal URL as printed in the 2013 Box 1 snapshot (historical).
TCGA_PORTAL_HISTORIC = "https://cancergenome.nih.gov"

# Box 1 — TCGA mission & strategy (condensed from Weinstein et al. 2013).
BOX1_TCGA_MISSION: list[str] = [
    "Generate, quality-control, merge, analyze, and interpret molecular profiles at DNA, RNA, protein, and epigenetic levels for hundreds of clinical tumors across types and subtypes.",
    "Core characterization includes exome sequence, SNP-array copy number, DNA methylation, mRNA and miRNA expression, and transcript splice variation; subsets add whole-genome sequencing and RPPA.",
    "Release data and results openly; develop technologies, SOPs, and a workforce for large-scale team science (Box 1 narrative).",
    "As of the manuscript snapshot, TCGA reported thousands of cases across many tumor types with a public portal (historical URL in TCGA_PORTAL_HISTORIC).",
]

# Figure 2 — Mermaid sketch of coordination flow (editable).
FIGURE2_MERMAID = """flowchart LR
  BCR[BCR: biospecimen QC] --> GCC[GCC / GSC: profiling]
  GCC --> DCC[DCC: repository]
  DCC --> FH[Firehose]
  DCC --> CB[cBioPortal]
  DCC --> AWG[AWGs: disease analyses]
  FH --> SYN[Synapse: Pan-Cancer freeze]
  CB --> SYN
  AWG --> SYN
  SYN --> GDAC[GDACs + community]
"""

# Twelve × six platform tumor *sample* counts from Table 1 (paper), keys aligned with platforms.py.
PANCAN12_TABLE1_PAPER: dict[str, dict[str, int | None]] = {
    "LUSC": {"rppa": 195, "methylation": 358, "copy_number": 345, "mutation": 178, "mirna": 332, "expression": 227},
    "READ": {"rppa": 130, "methylation": 162, "copy_number": 164, "mutation": 69, "mirna": 143, "expression": 71},
    "GBM": {"rppa": 214, "methylation": 405, "copy_number": 578, "mutation": 290, "mirna": 501, "expression": 495},
    "LAML": {"rppa": 194, "methylation": 198, "copy_number": 197, "mutation": 187, "mirna": 179, "expression": None},
    "HNSC": {"rppa": 212, "methylation": 310, "copy_number": 310, "mutation": 277, "mirna": 309, "expression": 303},
    "BLCA": {"rppa": 54, "methylation": 126, "copy_number": 126, "mutation": 99, "mirna": 121, "expression": 96},
    "KIRC": {"rppa": 423, "methylation": 457, "copy_number": 457, "mutation": 417, "mirna": 442, "expression": 431},
    "UCEC": {"rppa": 200, "methylation": 512, "copy_number": 511, "mutation": 248, "mirna": 497, "expression": 333},
    "LUAD": {"rppa": 237, "methylation": 431, "copy_number": 357, "mutation": 229, "mirna": 365, "expression": 355},
    "OV": {"rppa": 332, "methylation": 592, "copy_number": 577, "mutation": 316, "mirna": 454, "expression": 581},
    "BRCA": {"rppa": 408, "methylation": 888, "copy_number": 887, "mutation": 772, "mirna": 870, "expression": 817},
    "COAD": {"rppa": 269, "methylation": 420, "copy_number": 422, "mutation": 155, "mirna": 407, "expression": 192},
}

PANCAN12_TABLE1_PAPER_TOTALS: dict[str, int] = {
    "rppa": 2674,
    "methylation": 4855,
    "copy_number": 4932,
    "mutation": 3247,
    "mirna": 4628,
    "expression": 4080,
}

# Themes from the manuscript’s companion Pan-Cancer / TCGA analysis program (not reimplemented here).
COMPANION_THEMES: list[str] = [
    "Increased power for driver vs passenger detection when aggregating tumor types.",
    "Cross-tissue patterns in structural variation and whole-genome doubling.",
    "Pathway- and network-level integration of mutations, copy number, and epigenetics.",
    "Mutual exclusivity / co-occurrence maps (“fate maps”) across lineages.",
    "Separating tissue-specific from tissue-independent molecular substructure (transcript/protein/epigenome).",
    "Cross-lineage actionability and trial design for molecularly defined subsets.",
]

# Box 3 — major follow-on questions (verbatim themes, shortened where noted).
BOX3_RESEARCH_QUESTIONS: list[str] = [
    "Spectrum of nucleotide/dinucleotide changes by etiology (tobacco, pathogens, inflammation) across body sites.",
    "Will more tumor types and data sources increase analytic power?",
    "Molecular changes complementing pathology for lineage classification and management.",
    "Molecular profiles for therapeutic decision-making.",
    "Expression signatures for genomic events that transcend tissues.",
    "Mass spectrometry proteomics (e.g. CPTAC) extending omic analyses.",
    "Metabolomics for actionable processes.",
    "Distribution of protein family alterations across tumor types.",
    "Domain/pathway aberrations across lineages.",
    "Additional virally mediated initiation beyond known tumor types.",
    "Bacterial associations by lineage (e.g. Fusobacterium in colorectal).",
    "Design of therapies and trials to improve outcomes.",
]

# Figure 2 — coordination nodes (BCR → GCC/GSC → DCC → downstream).
WORKFLOW_NODES: tuple[str, ...] = (
    "BCR (Biospecimen Core Resource)",
    "GCC / GSC (Genome Characterization & Sequencing Centers)",
    "DCC (Data Coordinating Center)",
    "Firehose (Broad Institute)",
    "cBioPortal (MSKCC)",
    "Analysis Working Groups (AWG)",
    "Synapse (Sage Bionetworks) — Pan-Cancer data freeze",
    "GDACs (Genome Data Analysis Centers)",
)


def project_id(tumor_code: str) -> str:
    """Return GDC project_id (e.g. 'BRCA' -> 'TCGA-BRCA')."""
    if tumor_code not in _TCGA_PROJECT:
        raise KeyError(f"Unknown tumor code {tumor_code!r}; expected one of {PANCAN12_ORDER}")
    return _TCGA_PROJECT[tumor_code]


def all_project_ids() -> list[str]:
    return [project_id(c) for c in PANCAN12_ORDER]


def pancan12_project_filter() -> dict[str, Any]:
    """GDC filter: cases belonging to any of the twelve Pan-Cancer projects."""
    return {"op": "in", "content": {"field": "project.project_id", "value": all_project_ids()}}


def paper_summary_lines() -> list[str]:
    """Short printable overview tying this package to the manuscript."""
    return [
        f"Weinstein et al. ({PAPER_JOURNAL} {PAPER_YEAR}) — DOI {PAPER_DOI}",
        f"Pan-Cancer kickoff: {PANCAN_KICKOFF_MEETING}; manuscript data freeze: {DATA_FREEZE_DATE}",
        f"Manuscript cohort: {PAPER_TOTAL_TUMOR_SAMPLES} tumor samples; {PAPER_CORE_COHORT_N} ({PAPER_CORE_FRACTION:.0%}) with core assays (Box 2).",
        f"Historical Synapse bundle (paper): DOI {SYNAPSE_PANCAN12_DOI}",
        "This repository implements programmatic access via the NCI GDC API (current data release), not a byte replay of the 2012 freeze.",
    ]
