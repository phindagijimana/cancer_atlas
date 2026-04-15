# cancer_atlas — TCGA Pan-Cancer (2013 overview) + GDC tooling

This folder implements **programmatic access and reporting** aligned with the Pan-Cancer **overview** paper, using the **NCI Genomic Data Commons (GDC)** as the live data system. It does **not** re-execute every downstream consortium analysis; see [Downstream sources](#downstream-consortium-sources-catalog).

## Atlas CLI (`./atlas`)

Run from this directory (`cancer_atlas/`). The script sets `PYTHONPATH` so `pancancer` resolves without installation.

| Command | Purpose |
|--------|---------|
| `./atlas install` | Create `.atlas/logs`, ensure `python3`, run **quick** checks (imports only) |
| `./atlas start` | Background **HTTP** service: `python -m pancancer serve` (default http://127.0.0.1:8765/) |
| `./atlas stop` | Kill server using `.atlas/atlas.pid` |
| `./atlas logs` | `tail -f` the server log |
| `./atlas checks` | Full checks: imports + `GET https://api.gdc.cancer.gov/status` + `POST /cases` smoke |
| `./atlas checks --quick` | Offline: imports only |
| `./atlas pancancer …` | Pass-through, e.g. `./atlas pancancer full-report -o out.md` |

**HTTP endpoints** (when started): `GET /health`, `GET /ready` (imports + GDC status), `GET /paper` (DOI + summary lines), `GET /` help page.

**Environment:** `ATLAS_PORT`, `ATLAS_HOST` (defaults `8765`, `127.0.0.1`). State and logs live under `.atlas/` (gitignored).

Equivalent Python entry points: `python3 -m pancancer checks`, `python3 -m pancancer serve --port 8765`.

---

## Primary manuscript (local + canonical)

| Element | Source |
|--------|--------|
| Overview paper (PDF in repo) | `cancer_atlas.pdf` (NIH/PMC author manuscript variant may differ slightly from the journal PDF) |
| Same work, citable | Weinstein et al., *Nature Genetics* **45**, 1113–1120 (2013). **DOI:** https://doi.org/10.1038/ng.2764 |
| PMC HTML (Box 1–3, Fig. 1–2, Table 1 text) | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3919969/ |

**What we transcribe from this PDF/HTML:** twelve tumor codes, **Table 1** sample counts, **Box 2** cohort sizes (5074 / 4705 / 93%), Synapse `pancan12` reference (**DOI:** https://doi.org/10.7303/syn300013), meeting/freeze dates, and narrative bullets for Boxes 1 & 3 and Figure 2 workflow names — see `pancancer/constants.py`.

---

## NCI GDC (runtime API — all “live” numbers)

| Element | Implementation file(s) | API / documentation source |
|--------|-------------------------|----------------------------|
| HTTP JSON POST client | `pancancer/gdc.py` | **API base:** https://api.gdc.cancer.gov — **Getting started:** https://docs.gdc.cancer.gov/API/Getting_Started/Getting_Started/ |
| Case counts, filters | `pancancer/gdc.py` (`post`, `count_cases`) | **Search & retrieval:** https://docs.gdc.cancer.gov/API/Users_Guide/Search_and_Retrieval/ |
| File pagination, facets | `pancancer/gdc.py` (`iter_file_hits`, `files_facet_buckets`) | Same; `/files` endpoint with `facets` (e.g. `data_category`) |
| SSM case counts by project | `pancancer/gdc.py` (`mutated_cases_by_project`) | **Data analysis:** https://docs.gdc.cancer.gov/API/Users_Guide/Data_Analysis/ — endpoint `/analysis/mutated_cases_count_by_project` |
| Top mutated genes per project | `pancancer/gdc.py` (`top_mutated_genes_by_project`) | Same guide — `/analysis/top_mutated_genes_by_project` (filters use `cases.project.project_id` as in GDC examples) |

**Note:** GDC reflects **current** harmonization and file inventory, not a byte-identical replay of the 2012 Synapse freeze described in the 2013 paper.

---

## Six assay “platforms” (paper Table 1 ↔ GDC mapping)

| Element | Implementation | Source of mapping |
|--------|------------------|-------------------|
| RPPA, methylation, CNV, MAF, miRNA, RNA quant **proxies** | `pancancer/platforms.py` | **Conceptual layers** from the paper’s Figure 1 / Table 1 (Weinstein et al., above). **Field names** chosen to match GDC `files.data_type` / `files.data_category` as used in GDC’s own aggregation responses (validated against https://api.gdc.cancer.gov). |

---

## Inventory & reports

| Element | File(s) | Source |
|--------|---------|--------|
| Table 1–style **case × platform** matrix | `pancancer/inventory.py`, `python -m pancancer inventory` | Combines **paper** tumor list + **GDC** case/file filters above |
| Static 2013 Table 1 | `pancancer/constants.py` (`PANCAN12_TABLE1_PAPER`, totals) | **Table 1** in Weinstein et al. / PMC3919969 |
| Full Markdown report | `pancancer/report.py`, `pancan12_full_report.md` | **Structure** follows paper sections (abstract themes, Box 1–2, Fig. 2 mermaid, Table 1, limitations); **numeric** GDC sections from API |
| Cross-tumor file stack table | `pancancer/cross_tumor.py` | GDC `/files` facet `data_category` over `cases.project.project_id` ∈ pancan12 |
| Gene recurrence heuristic | `pancancer/cross_tumor.py` | **Theme** from paper (shared vs lineage-specific alterations); **method** = overlap of GDC top-mutated-gene lists (not from a specific equation in the PDF) |
| Figure 2 Mermaid | `pancancer/constants.py` (`FIGURE2_MERMAID`) | **Figure 2** / Box 2 process description (BCR → GCC/GSC → DCC → Firehose / cBioPortal / AWG → Synapse → GDACs) in Weinstein et al. |
| Downstream paper index | `pancancer/downstream_catalog.py` | **Per-row DOIs** (Kandoth, Lawrence, Ciriello, Zack, Hoadley, Akbani, Hamilton miRNA, Weisenberger, MC3, PCAWG flagship) — see `python -m pancancer program-catalog --detail` |

---

## Manifests (file download hooks)

| Element | File(s) | Source |
|--------|---------|--------|
| UUID lists for `gdc-client` | `pancancer/manifest.py`, `python -m pancancer manifest` | GDC **Data Transfer Tool** pattern: https://docs.gdc.cancer.gov/Data_Transfer_Tool/Users_Guide/Getting_Started/ — manifests are standard GDC file UUID lists |

---

## CLI entry points

| Command | Defined in | Sources (same as above) |
|---------|-----------|-------------------------|
| `python -m pancancer …` | `pancancer/__main__.py` | GDC API + paper constants |
| `pancan12_gdc_inventory.py` | repo root | Thin wrapper → `pancancer/inventory.py` |
| `Makefile` | `Makefile` | Invokes the same CLI |

---

## Downstream consortium sources (catalog only)

Each entry in `pancancer/downstream_catalog.py` lists **title, journal, year, DOI,** and **reference tooling / data hints**. Those DOIs are the **sources** for methods we do **not** re-implement. Export:

```bash
python -m pancancer program-catalog
python -m pancancer program-catalog --detail
```

---

## Optional reading (summary in repo)

`cancer_atlas.md` — human-readable summary of the **paper** and how this code relates; **this README** is the **implementation ↔ source** map.

## Builder review (Inzira Labs style)

- **`atlas_br.md`** — filled Builder Review for **this** project (mirrors the structure of `LeGUI_br.md`).
- **`build_reviewer.docx`** — reusable **criteria template** (dimensions + prompts) for any methods + implementation review.

---

## License / data use

TCGA data use is governed by **NCI GDC** and, for controlled files, **dbGaP** policies. This repository’s code does not redistribute TCGA primary data; it queries public API endpoints and can write manifests for your own downloads.
