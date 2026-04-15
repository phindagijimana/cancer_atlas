# Builder Review — Atlas / TCGA Pan-Cancer (Weinstein et al. 2013) + GDC tooling

Evaluation of the *Nature Genetics* Pan-Cancer **overview** paper and this workspace’s implementation, using the **Inzira Labs Builder Review** style (usability, reproducibility, performance, generalization, clinical use, interpretability, integration, limitations, and builder-oriented conclusions). Full criteria templates may be kept **locally** (e.g. `build_reviewer.docx` / Markdown copies); they are **not** required in the minimal GitHub tree.

**Primary reference:** Weinstein JN, Collisson EA, Mills GB, et al.; Cancer Genome Atlas Research Network. *The Cancer Genome Atlas Pan-Cancer analysis project.* Nat Genet. 2013;45(10):1113–1120. https://doi.org/10.1038/ng.2764 — PMC: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3919969/

**Typical local layout:** `pancancer/` (Python package), `./atlas` (`install`, `start`, `stop`, `logs`, `checks`, `pancancer` passthrough), `README.md`, `cancer_atlas.md`, `pancan12_full_report.md`; optional local `cancer_atlas.pdf`; runtime state under `.atlas/` (logs, PID). **Live data** from **NCI GDC** (https://api.gdc.cancer.gov); no TCGA primary data shipped in-repo.

---

## Context

The manuscript is a **program overview**, not a single method paper: it defines the **pancan12** cohort (twelve tumor types), six assay layers (Figure 1 / Table 1), **Boxes 1–3**, **Figure 2** data coordination (BCR → GCC/GSC → DCC → Firehose / cBioPortal / AWG → Synapse → GDACs), and points to **companion analysis papers** (drivers, copy number, integrative subtypes, etc.). The 2012 **Synapse** freeze (`pancan12`) is historical; **GDC** is the modern public access path.

This workspace adds **programmatic access and reporting**: GDC REST clients, Table 1–style **case × platform** inventory (modern file-type proxies), mutation-index summaries, cross-tumor heuristics, a **downstream catalog** (DOIs / tooling hints), optional **local HTTP** service (`pancancer serve`), and **`./atlas`** lifecycle commands—not a re-implementation of MutSigCV, GISTIC2, MC3, or integrative clustering pipelines.

---

## Platform fit and reproducibility

### Usability

**Published offering**

- Conceptual map of **multi-omic TCGA** coordination across tumor types; Table 1 sample counts; research questions for cross-lineage biology and trial design.
- Data access moved from manuscript-era Synapse bundles to **GDC Portal** and APIs for today’s builders.

**This implementation**

- **Strength:** **Stdlib-only** Python; no pip install required for core flows; **`./atlas install`** / **`checks`** for quick validation; **`python -m pancancer full-report`** produces a single Markdown artifact aligned with paper sections; **`README.md`** maps each code element to **paper + GDC** sources.
- **Friction:** **Network** required for live inventory and GDC analysis endpoints; **controlled-access** MAFs need **dbGaP + GDC token** for download—manifests list UUIDs but do not bypass policy.
- **Hidden steps:** GDC **data release** and case bookkeeping differ from the 2012 freeze; numbers will **not** match Table 1 exactly without historical snapshots.

### Reproducibility

**What the paper supports**

- Explicit **tumor codes**, **freeze date**, cohort sizes (5074 samples; 4705 with core assay classes in Box 2), and **Table 1** platform columns as **sample counts** in the author manuscript.

**Gaps for an external builder**

- End-to-end **numeric** replication of Table 1 on **today’s** GDC uses **case** counts and **current** harmonization—documented as an analog, not a byte replay.
- **Companion result papers** (Kandoth, Lawrence, Zack, Hoadley, etc.) are **catalogued** in `pancancer/downstream_catalog.py`; they are **not** executed in this repo.

**Observed**

- **`./atlas checks`** and **`GET /ready`** validate **imports + GDC `/status` + `/cases` smoke**—suitable CI gates for “can we reach real infrastructure?” not for reproducing consortium statistics.

---

## Performance, generalization, and comparison

### Performance (real vs reported)

**Paper**

- Programmatic goals: statistical power, cross-tissue patterns, pathway integration—**wall time** is consortium-scale and not benchmarked as a single CLI latency in the overview.

**Builder expectation**

- **`full-report` with live inventory** triggers **many** GDC POSTs (order of minutes on typical networks); **`--skip-inventory`** or **`make report-fast`** reduces load.
- **This build:** no profiling of GDC vs Firehose; **`top_mutated_genes`** reflects GDC’s **precomputed index**, not MutSig-style significance.

### Generalization

- **Pancan12** is **adult-heavy**, TCGA-centric; **pediatric** (TARGET), **ICGC**, **PCAWG** are out of scope for the default constants (though `downstream_catalog` mentions PCAWG as a distinct program).
- **Regulatory:** TCGA data use follows **GDC/dbGaP**; this code does not constitute a **clinical decision support** product.

### Comparison to existing methods

- **vs Synapse-only workflows:** GDC API + **`gdc-client`** is the **maintained** path for new builders; this repo documents the mapping.
- **vs full Pan-Cancer replication stacks:** **MutSigCV / GISTIC2 / iCluster+** remain **external**; **`program-catalog`** lists DOIs and reference tooling.

---

## Clinical relevance, interpretability, and integration

### Clinical relevance

- **Research / translational:** high-level **cross-tumor** themes (actionable alterations, trial design across histologies) match the paper’s intent; **not** a diagnostic or treatment recommendation engine.
- **Clinical production:** **out of scope**; mutation lists from API indices are **not** validated for patient care.

### Interpretability and trust

- **Strength:** Static **2013 Table 1** side-by-side with **live** inventory; **Figure 2** Mermaid; **Box 1–3** text surfaced in **`paper-info`** and reports; **downstream catalog** clarifies what is **not** re-run here.
- **Trust limits:** **Top-mutated-gene** rankings conflate **frequency** with **driver** status; **gene recurrence** across top-N lists is a **heuristic** only.

### Integration potential

- **Research integration:** Manifests for **`gdc-client`**, JSON **`/health` / `/ready`** for orchestration, Markdown reports for notebooks/publishing pipelines.
- **Clinical integration:** would require institutional **governance**, controlled-access **pipelines**, and validated analytics—**not** provided.
- **This repo’s `./atlas`** improves **operability** (install/start/stop/logs/checks) for the **local helper service**, not PACS/EMR connectivity.

---

## Limitations and failure modes

- **Not** a replay of the **2012 Synapse** `pancan12` freeze.
- **Not** a substitute for **MC3**, **MutSigCV**, **GISTIC2**, **MEMo/OncoSign**, **iCluster+**, or other **companion** methods.
- **HTTP service** binds **localhost** by default; no auth—suitable for **dev** only.
- **NFS/home latency** may slow large manifest enumeration or report generation; prefer local disk for heavy **`gdc-client`** downloads.
- **Long-tail** biology and **pathway-level** claims in the paper require **downstream** analyses not bundled here.

---

## Builder insight

The overview paper is **strong on framing** a **multi-tumor, multi-platform** commons and the **coordination** story (**Figure 2**). The **builder gap** is **not** source availability of TCGA—it is **choosing the right tier of replication**: **GDC inventory + API smoke tests** (this repo) vs **full consortium recomputation** (external stacks + controlled data).

**Potential extensions (system-level)**

- **CI workflow** running **`./atlas checks`** on a schedule (networked runner).
- **Pinned** small **JSON fixtures** (mocked GDC responses) for offline unit tests—optional; keep live checks separate.
- **Container image** with Python 3 + this tree + **`gdc-client`** for download-heavy workflows.
- **Snakemake** (or similar) stub per **`downstream_catalog`** row for teams that want one analysis at a time.

---

## References (selected)

- Weinstein et al. 2013 *Nat. Genet.* — Pan-Cancer overview (DOI above).
- NCI GDC API docs: https://docs.gdc.cancer.gov/API/Getting_Started/Getting_Started/
- `README.md` — implementation ↔ source map for this folder.
- `pancancer/downstream_catalog.py` — companion papers / MC3 / PCAWG pointers.
- `build_reviewer.docx` — generic Builder Review criteria template (local).

---

*Last updated: 2026-04-15.*
