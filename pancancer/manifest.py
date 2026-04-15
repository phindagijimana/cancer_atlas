"""Write GDC file manifests for gdc-client download (Figure 2 'data pull' step)."""

from __future__ import annotations

import pathlib

from pancancer.gdc import and_filter, iter_file_hits
from pancancer.platforms import platform_by_key
from pancancer.constants import project_id


def write_manifest_for_platform(
    tumor_code: str,
    platform_key: str,
    out_path: str | pathlib.Path,
    access: str | None = None,
) -> int:
    """Emit one file UUID per line for `gdc-client download -m`.

    access: None = no access filter (includes controlled data such as MAFs; requires dbGaP + GDC token to download).
    Use ``open`` for public-only slices (many mutation files are *controlled*, so counts may be zero).
    """
    spec = platform_by_key(platform_key)
    parts = [
        {"op": "in", "content": {"field": "cases.project.project_id", "value": [project_id(tumor_code)]}},
        spec.case_filter,
    ]
    if access is not None:
        parts.append({"op": "in", "content": {"field": "access", "value": [access]}})
    filt = and_filter(*parts)
    path = pathlib.Path(out_path)
    n = 0
    with path.open("w", encoding="utf-8") as f:
        for hit in iter_file_hits(filt, fields=["file_id", "file_name", "data_format"], page_size=100):
            fid = hit.get("file_id")
            if fid:
                f.write(fid + "\n")
                n += 1
    return n
