# Summary: The Cancer Genome Atlas Pan-Cancer Analysis Project

This document summarizes the **overview / perspective paper** that introduces TCGA’s **Pan-Cancer** initiative (not a single primary data-analysis paper, but the framing article for a coordinated publication set).

---

## Citation

**Title:** The Cancer Genome Atlas Pan-Cancer Analysis Project  

**Authors:** John N. Weinstein, Eric A. Collisson, Gordon B. Mills, Kenna M. Shaw, Brad A. Ozenberger, Kyle Ellrott, Ilya Shmulevich, Chris Sander, Joshua M. Stuart, and the Cancer Genome Atlas Research Network  

**Journal:** *Nature Genetics* (2013), **45**(10): 1113–1120  

**DOI:** [10.1038/ng.2764](https://doi.org/10.1038/ng.2764)  

**Note:** The PDF in this folder is an **NIH Public Access / author manuscript** version; wording and pagination may differ slightly from the final journal PDF.

---

## One-sentence takeaway

TCGA profiled many tumors at DNA, RNA, protein, and epigenetic levels; **Pan-Cancer** pools the **first twelve** tumor types into one harmonized resource so researchers can find **shared biology and therapeutic patterns across organs**, not only within a single cancer type.

---

## Why this paper exists

- Cancer varies by **site**, **cell of origin**, and **genomic alteration spectrum**, and much of that landscape was still **incompletely mapped** per lineage.
- **TCGA** was created to profile large numbers of tumors and discover aberrations at multiple molecular layers.
- **Pan-Cancer** is the deliberate next step: use that depth to build an **integrated picture of commonalities, differences, and cross-cutting themes** across lineages, with the long-term aim of **extending therapies** that work in one cancer to others with **similar molecular profiles**.

---

## Background: what single-tumor studies already achieved

The paper situates Pan-Cancer relative to **disease-specific** genomics:

- Cancer is treated as a **genomic disease**; historically, oncogenes and tumor suppressors were found by functional assays, LOH, and later **systematic** tumor-type projects (including TCGA per cancer).
- That work yielded **novel drivers**, **molecular subtypes**, and **biomarkers** with clinical impact.
- **Examples cited in the text:** breast subtypes (luminal A/B, HER2, basal-like) and different management; **BRAF V600** and melanoma targeted therapy; growing targeted treatment in lung cancer based on driver lesions.
- **Genome-shaping processes** (e.g. chromothripsis, chromoplexy, kataegis) illustrate how large-scale profiling informs **tumor evolution** (with pointers to broader reviews).

---

## Why analyze *across* tumor types?

### Statistical and biological leverage

- **Larger effective cohorts** help narrow copy-number peaks, improve detection of **recurrent** mutations/structural events, and reveal **cross-tumor** themes.
- Data also expose **“long tails”**: many samples carry **alterations not shared** with most of the cohort; still, those alterations often **converge on shared pathways**.
- **Rare** mutations can be supported as drivers when **aggregated across types** (e.g. **hotspots in protein domains**), suggesting **new targets**—but **passenger vs driver** and **actionability** need **functional follow-up** and more samples.
- The paper contrasts targeting a **limited set of validated drivers** (on the order of ~140 at the time, per cited work) with the **much harder** problem of **one-off** therapies for **thousands** of long-tail events.

### Organ-of-origin vs molecular similarity

- Historically, research and clinical organization were often **“siloed” by tumor type**; molecular data increasingly show **shared features across organs** and **heterogeneity within the same organ**.
- **Cross-organ similarities (examples in text):**
  - **TP53** and related transcriptional patterns linking high-grade serous ovarian, serous endometrial, and basal-like breast carcinomas.
  - **ERBB2/HER2** altered in subsets of glioblastoma, gastric, serous endometrial, bladder, and lung cancers, with **cross-lineage** implications for HER2-directed therapy in some cases.
  - Shared **BRCA1/2 pathway** disruption themes (e.g. serous ovarian and basal-like breast).
  - **Microsatellite instability** in colorectal and endometrial tumors.
  - **POLE**-related **ultramutator** phenotype in colon and endometrial cancers.
- **Same gene, different consequence (example):** **NOTCH**—loss/inactivation in several **squamous** contexts vs activating mutations in some **liquid** tumors.

**Main message:** a **comprehensive, histology-independent** view helps transfer **etiologic and therapeutic** insights across diseases and clarifies **how tissue context changes mutation impact**—important for therapy.

---

## What the Pan-Cancer Project is (scope of this article)

- **Launch:** working meeting **26–27 October 2012**, Santa Cruz, California.
- **Near-term “data freeze”:** within about **two months**, based on the **first twelve** TCGA tumor types, each with **six** profiling layers (see below and Figure 1 in the paper).
- **Goals:**
  - Assemble **consistent, coherent** TCGA data **across tumor types and platforms**.
  - Analyze and interpret jointly (**Box 2** in the paper).
- **Framing for the future:** repeat and extend as **new tumor types** and **other consortia** (e.g. **TARGET**, **ICGC**) add data; stress on **functional validation** (e.g. **CTD2**) and **pathway/network** programs (e.g. **ICBP**).

This paper **outlines the program** and **introduces the first coordinated batch** of companion manuscripts from the enterprise.

---

## Major scientific questions the Pan-Cancer collection addresses

The article lists representative questions (with pointers to companion work—some cited as in press/personal communication at the time of writing):

1. **Power for drivers:** Does pooling tumor types help separate **drivers** from **passengers**? (Including methods that use **replication timing**, **expression**, and **background mutation** structure.)
2. **Structural variation and tissue context:** What **tissue associations** explain large-scale genomic reorganization? (Including **whole-genome duplication** timing/rate patterns when data are collated across types.)
3. **Pathways and actionability:** What pathways matter when **all** mutation types and tissues are considered—e.g. **chromatin remodeling** as a **pan-cancer** theme via **rare events aggregated**, **multi-omic integration**, **ensemble driver methods**, and **pathway/network aggregation**.
4. **Mutual exclusivity / co-occurrence:** Does a **pan-tissue** view yield a clearer **“fate map”** of alternative routes to carcinogenesis?
5. **Subtyping beyond tissue:** Can molecular subtypes separate **tissue-specific** from **tissue-independent** biology? The text notes **strong tissue influence** on transcript/protein state of pathways; **subtracting tissue signal** can reveal **immune/stromal** signatures that **cross tumor boundaries**; **cross-lineage** commonalities include **hormonal** links among breast/ovarian/endometrial cancers and a shared **squamous** signature across several sites.
6. **Cross-lineage actionability:** Which lesions actionable in one lineage **generalize** to others—supporting **broader indications** for targeted drugs? (Including **machine-learning** principles for outcome prediction from integrated cross-tissue data.)

---

## Limitations the authors emphasize

- **Platform heterogeneity and batch effects:** shifts to denser methylation arrays, different **exome capture**, **RNA-seq** alongside arrays, evolving **RPPA** antibody panels—requires careful **batch-effect** assessment and **best practices**.
- **Clinical data heterogeneity:** variable depth/quality of demographics, pathology, behavior, and **outcomes** by tumor type (e.g. mature survival for some cancers vs others).
- **Incomplete uniform covariates:** e.g. **infection status** not uniformly recorded—limits some **viral etiology** analyses across all types.
- **Stage/grade not directly comparable** across diseases—reflects real clinical taxonomy tied to organ.
- **Statistical pitfalls of pooling:** risk of **missing lineage-specific** signals (“dilution”) or **inflating false positives** if analyses ignore structure of single-tumor studies.
- **Interpretation:** rare events must not be **obscured** by lineage-dominant patterns; methods should account for **tissue differences** in mutation rate, CN patterns, and **genetic/epigenetic background**.

Despite limits, the authors describe the publication set as a **landmark** toward a unified molecular understanding, with **open questions** listed in **Box 3**.

---

## Future directions (as discussed in the paper)

- More samples per type and more tumor types to capture **rare drivers** in heterogeneous tumors.
- Stronger links to **high-quality clinical outcomes**, **validation**, and **trials**.
- Better separation of **tumor vs stromal** signal (e.g. microdissection, sorting).
- Added dimensions: **histone** profiling, **mass spectrometry** proteomics, **single-cell** sequencing, **longitudinal** primary vs recurrence/metastasis cohorts (metastasis biology, including site-specific spread).
- **Whole-genome** sequencing at scale: **non-coding** alterations, regulatory elements, **ncRNA**, mobile elements/viruses, and GWAS context for **inherited risk**.
- **Systems/pathway** views to translate findings into **therapeutic hypotheses** with experimental follow-up.

---

## From cohorts to patients

- Hope: cross-tumor analyses inform **clinical decisions**, **novel agents**, and **adaptive, biomarker-driven trials** that **cross traditional organ boundaries**.
- **Public data coordination:** Pan-Cancer TCGA sets were centralized for community use; the paper stresses TCGA as a large **integrative** resource despite coordination challenges.
- **Trial design:** biomarker-enriched trials may increase power and reduce size/cost/duration; cell-line pharmacogenomics work is cited as supporting **cross-lineage** predictors of drug response.

---

## TCGA mission and strategy (Box 1 — condensed)

- TCGA aims to generate and integrate **multi-omic** profiles (exome sequence, SNP-array CN, methylation, mRNA/miRNA, splice variation; plus **subset** whole-genome sequencing and **RPPA**).
- Broader goals: technology development, detecting cancer-specific alterations, **open data**, SOPs for large projects, and training a **team-science** workforce.
- As of a mid-2013 snapshot in the paper, TCGA had mapped patterns across **thousands** of cases and **many** tumor types, with data portal at **cancergenome.nih.gov** (historical URL in the manuscript; today’s resources are typically accessed via **GDC** and related portals).

---

## Pan-Cancer data coordination (Box 2 — condensed)

- **Freeze date:** **21 December 2012** (“**pancan12**”).
- **Twelve tumor types (abbreviations):** **GBM, OV, BRCA, LUSC, LUAD, COAD, READ, KIRC, UCEC, BLCA, HNSC, LAML**—chosen for maturity, sample size, and primary analysis publication/submission status.
- **Scale:** **5,074** tumor samples in the joint set; for **93%** (**4,705** samples), at least one assay from each broad class (**genomic, epigenomic, gene expression**) was available (see **Table 1** in the paper for per-platform counts).
- **Six platform classes** in the freeze: **RPPA**, **DNA methylation**, **copy number**, **mutation (exome)**, **miRNA**, **expression (RNA-seq + array)**.
- **Workflow (high level):** biospecimen core resource → genome characterization / sequencing centers → **DCC**; distribution through pipelines such as **Firehose** and **cBioPortal**; Pan-Cancer coordination via **Synapse** (Sage Bionetworks) with provenance/DOIs/APIs. (The manuscript gives a Synapse ID/DOI for **pancan12** artifacts.)

---

## Additional long-term questions (Box 3 — topics only)

Examples include mutational signatures by **etiology** (tobacco, pathogens, inflammation); richer data integration; molecular classification complementing pathology; therapy stratification; **cross-tissue** expression signatures tied to genomic events; deeper **proteomics/metabolomics**; domain/pathway distribution across lineages; broader **viral** and **microbial** associations; and whether these lines of evidence improve **trial design** and **outcomes**.

---

## Figures (what they illustrate)

- **Figure 1:** The **12 tumor types**, the **multi-platform “data stack”** per sample, and conceptual **pathway hubs** activated/deactivated across tissues.
- **Figure 2:** **Data flow** from BCR → GCC/GSC → DCC → Firehose/cBioPortal → analysis working groups, with Pan-Cancer **freeze** assembly in **Synapse** and GDAC participation.

---

## How to use this summary

- For **methods and results** of specific analyses (mutation calling, copy number pan-cancer patterns, clustering, etc.), read the **companion Pan-Cancer papers** referenced inside this overview and the primary TCGA tumor “marker” papers.
- This file is meant to capture the **motivation, design, limitations, and implications** of the **Pan-Cancer program** as described in Weinstein et al., 2013.

---

## Runnable implementation (GDC)

Weinstein et al. is a **coordination and perspective** paper: it defines the **pancan12** cohort, **six assay layers**, **Box 1–3** questions, and **Figure 2** data flow—it does **not** specify a single algorithm or a portable codebase. A literal “full” replication of TCGA production (BCR → GCC/GSC → DCC → Firehose → Synapse) is **not** something this repo re-implements; that stack is institutional infrastructure.

What **is** implemented here is a **faithful programmatic layer** over the same scientific objects the paper names, using today’s **NCI Genomic Data Commons REST API** (current release; not a byte-for-byte replay of the December 2012 freeze):

| Paper element | Code / behavior |
|---------------|-----------------|
| Twelve tumor codes + Table 1 order | `pancancer/constants.py` (`PANCAN12_ORDER`, static **2013 Table 1** sample counts, Box 2 numbers, Synapse DOI, workflow node list, Box 3 prompts) |
| Six assay “platforms” | `pancancer/platforms.py` — each mapped to **GDC file/case filters** (modern proxies for RPPA, methylation, CNV, MAF, miRNA, RNA quant) |
| Table 1–style availability | `pancancer/inventory.py` + `python -m pancancer inventory` (live **case** counts); `--with-paper-table` appends the **static 2013** table for comparison |
| Cross-tumor mutation burden (SSM case counts) | `python -m pancancer analysis-ssm-counts` → `/analysis/mutated_cases_count_by_project` |
| Pan-tumor “top mutated genes” preview | `python -m pancancer analysis-top-genes` → `/analysis/top_mutated_genes_by_project` per tumor |
| Cross-tumor gene **recurrence** (heuristic) | `python -m pancancer analysis-recurrent-genes` — genes appearing in several tumors’ top-*N* lists |
| Pan-tumor **file stack** (omic breadth) | `pancancer/cross_tumor.py` — GDC `data_category` facet over all pancan12 files (used by the full report) |
| **Full orchestrated report** (all of the above in one Markdown file) | `python -m pancancer full-report -o pancan12_full_report.md` (use `--skip-inventory` to skip the slow Table‑1 analog) |
| Figure 2 “pull files for analysis” | `python -m pancancer manifest` → UUID list for official **`gdc-client download -m`** (default **any** access; MAFs are usually **controlled**—dbGaP + token required to fetch) |
| One-shot script | `pancan12_gdc_inventory.py` (wrapper around `inventory`) |

**Stdlib only** — no pip packages required.

```bash
# Manuscript metadata + Box 3 / workflow bullets
python -m pancancer paper-info

# Live GDC “Table 1 analog” (+ optional static 2013 table)
python -m pancancer inventory --format markdown
python -m pancancer inventory --format tsv --with-paper-table

# Cross-tumor somatic mutation coverage & gene rankings (API-backed)
python -m pancancer analysis-ssm-counts
python -m pancancer analysis-top-genes --top-n 15 --format markdown

# Manifest for gdc-client (example: BRCA annotated MAFs)
python -m pancancer manifest --tumor BRCA --platform mutation --output brca_maf_uuids.txt

# Single file: manuscript structure + static Table 1 + live GDC summaries + Box 3 checklist
python -m pancancer full-report -o pancan12_full_report.md
python -m pancancer full-report -o report.md --skip-inventory --top-n-genes 15
```

A **pre-generated** full report (including the live Table 1 analog) is checked in as `pancan12_full_report.md`. Regenerate it after GDC or code changes with the command above.

**Out of scope for in-repo execution:** MutSigCV / **MC3** consensus calling, **GISTIC2**-scale SCNA recurrence, **MEMo** / **OncoSign** exclusivity networks, **iCluster+** multi-omic integration, **RBN** RPPA normalization, and the rest of the **companion result papers**—those require the original consortium code, harmonized level-3 inputs, and often **dbGaP** access. This repository **indexes** them (DOIs, method families, data hints) via:

```bash
python -m pancancer program-catalog
python -m pancancer program-catalog --detail
```

**Makefile:** `make help`, `make install`, `make checks`, `make report`, `make catalog`, `make report-fast` in this directory.

**Atlas shell:** `./atlas install | start | stop | logs | checks | pancancer …` — see `README.md` (local HTTP service on `127.0.0.1:8765` by default).

The checked-in **`pancan12_full_report.md`** now ends with a **downstream catalog table** summarizing that program map.

---

## Local copy

A PDF of the article is stored alongside this note as `cancer_atlas.pdf` in the same directory.
