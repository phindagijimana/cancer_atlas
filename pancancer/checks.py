"""Health and smoke checks for Atlas (GDC reachability + optional API smoke)."""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from typing import Any

GDC_STATUS_URL = "https://api.gdc.cancer.gov/status"
GDC_API = "https://api.gdc.cancer.gov"


def _http_get_json(url: str, timeout: int = 60) -> dict[str, Any]:
    req = urllib.request.Request(url, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def check_imports() -> tuple[bool, str]:
    try:
        import pancancer.gdc  # noqa: F401
        import pancancer.inventory  # noqa: F401
        import pancancer.report  # noqa: F401
    except Exception as e:
        return False, f"import failed: {e}"
    return True, "pancancer modules import OK"


def check_gdc_status(timeout: int = 60) -> tuple[bool, str]:
    try:
        data = _http_get_json(GDC_STATUS_URL, timeout=timeout)
        return True, f"GDC status OK: {json.dumps(data)[:200]}"
    except urllib.error.HTTPError as e:
        return False, f"GDC status HTTP {e.code}"
    except Exception as e:
        return False, f"GDC status unreachable: {e}"


def check_gdc_cases_smoke(timeout: int = 90) -> tuple[bool, str]:
    """Single lightweight POST /cases (size 0) smoke test."""
    import json as _json

    from pancancer.gdc import post

    try:
        out = post(
            "/cases",
            {
                "filters": {
                    "op": "in",
                    "content": {"field": "project.project_id", "value": ["TCGA-BRCA"]},
                },
                "size": 0,
            },
            timeout=timeout,
        )
        total = out.get("data", {}).get("pagination", {}).get("total")
        return True, f"GDC /cases smoke OK (TCGA-BRCA total={total})"
    except Exception as e:
        return False, f"GDC /cases smoke failed: {e}"


def run_all_checks(*, quick: bool = False, json_out: bool = False) -> int:
    """Run checks; return 0 if all pass, 1 otherwise."""
    results: list[tuple[str, bool, str]] = []

    ok, msg = check_imports()
    results.append(("imports", ok, msg))

    if not quick:
        ok, msg = check_gdc_status()
        results.append(("gdc_status", ok, msg))
        ok, msg = check_gdc_cases_smoke()
        results.append(("gdc_cases_smoke", ok, msg))

    all_ok = all(r[1] for r in results)

    if json_out:
        print(json.dumps([{"name": n, "ok": o, "message": m} for n, o, m in results], indent=2))
    else:
        for name, o, m in results:
            sym = "OK " if o else "FAIL"
            print(f"[{sym}] {name}: {m}")

    return 0 if all_ok else 1
