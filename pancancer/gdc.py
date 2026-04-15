"""NCI GDC REST helpers (cases, files, analysis)."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any, Iterator

GDC_API = "https://api.gdc.cancer.gov"


def post(endpoint: str, payload: dict[str, Any], timeout: int = 300) -> dict[str, Any]:
    """POST JSON to GDC API. `endpoint` is a path such as '/cases'."""
    url = f"{GDC_API}{endpoint if endpoint.startswith('/') else '/' + endpoint}"
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GDC HTTP {e.code} for {endpoint}: {detail}") from e


def count_cases(filter_obj: dict[str, Any]) -> int:
    data = post("/cases", {"filters": filter_obj, "size": 0})
    return int(data["data"]["pagination"]["total"])


def iter_file_hits(
    filter_obj: dict[str, Any],
    fields: list[str],
    page_size: int = 100,
) -> Iterator[dict[str, Any]]:
    """Paginate /files hits (stable ordering by file id)."""
    from_ = 0
    while True:
        payload: dict[str, Any] = {
            "filters": filter_obj,
            "fields": ",".join(fields),
            "size": page_size,
            "from": from_,
        }
        data = post("/files", payload)
        hits = data["data"]["hits"]
        if not hits:
            break
        for h in hits:
            yield h
        from_ += len(hits)
        total = int(data["data"]["pagination"]["total"])
        if from_ >= total:
            break


def mutated_cases_by_project(filter_obj: dict[str, Any] | None = None) -> dict[str, int]:
    """Map project_id -> count of cases with SSM data (analysis endpoint)."""
    payload: dict[str, Any] = {"size": 0}
    if filter_obj is not None:
        payload["filters"] = filter_obj
    raw = post("/analysis/mutated_cases_count_by_project", payload)
    out: dict[str, int] = {}
    for b in raw.get("aggregations", {}).get("projects", {}).get("buckets", []):
        key = b["key"]
        inner = b.get("case_summary", {}).get("case_with_ssm", {})
        out[key] = int(inner.get("doc_count", 0))
    return out


def top_mutated_genes_by_project(project_id: str, size: int = 20, score: str = "mutated_cases") -> list[dict[str, Any]]:
    """Top mutated genes for a single TCGA project (GDC precomputed index)."""
    payload = {
        "filters": {"op": "in", "content": {"field": "cases.project.project_id", "value": [project_id]}},
        "size": size,
        "score": score,
    }
    data = post("/analysis/top_mutated_genes_by_project", payload)
    return list(data.get("data", {}).get("hits", []))


def and_filter(*parts: dict[str, Any]) -> dict[str, Any]:
    return {"op": "and", "content": list(parts)}


def files_facet_buckets(filter_obj: dict[str, Any], facet: str) -> list[tuple[str, int]]:
    """Return (bucket_key, doc_count) from a /files aggregation (e.g. facet='data_category')."""
    data = post("/files", {"filters": filter_obj, "size": 0, "facets": facet})
    agg = data.get("data", {}).get("aggregations", {}).get(facet, {})
    buckets = agg.get("buckets", [])
    return [(str(b["key"]), int(b["doc_count"])) for b in buckets]
