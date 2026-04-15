"""Minimal local HTTP service for Atlas (health, readiness, paper metadata)."""

from __future__ import annotations

import json
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from pancancer.checks import check_gdc_status, check_imports
from pancancer.constants import PAPER_DOI, paper_summary_lines


def _send_json(handler: BaseHTTPRequestHandler, code: int, payload: dict[str, Any]) -> None:
    body = json.dumps(payload, indent=2).encode("utf-8")
    handler.send_response(code)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


def make_handler() -> type[BaseHTTPRequestHandler]:
    class AtlasHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:
            sys.stderr.write("%s - - [%s] %s\n" % (self.address_string(), self.log_date_time_string(), format % args))

        def do_GET(self) -> None:  # noqa: N802
            parsed = urllib.parse.urlparse(self.path)
            path = parsed.path.rstrip("/") or "/"

            if path == "/health":
                _send_json(self, 200, {"status": "ok", "service": "atlas", "paper_doi": PAPER_DOI})
                return
            if path == "/ready":
                ok_i, msg_i = check_imports()
                ok_g, msg_g = check_gdc_status(timeout=45)
                ready = ok_i and ok_g
                _send_json(
                    self,
                    200 if ready else 503,
                    {"ready": ready, "checks": {"imports": {"ok": ok_i, "message": msg_i}, "gdc": {"ok": ok_g, "message": msg_g}}},
                )
                return
            if path == "/paper":
                _send_json(self, 200, {"doi": PAPER_DOI, "summary": paper_summary_lines()})
                return
            if path == "/" or path == "/help":
                html = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Atlas</title></head><body>
<h1>Atlas (Pan-Cancer tooling)</h1>
<ul>
<li><a href="/health">/health</a> — process up</li>
<li><a href="/ready">/ready</a> — imports + GDC status</li>
<li><a href="/paper">/paper</a> — manuscript DOI + summary lines</li>
</ul>
<p>CLI: <code>./atlas checks</code>, <code>python -m pancancer …</code></p>
</body></html>"""
                b = html.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(b)))
                self.end_headers()
                self.wfile.write(b)
                return

            _send_json(self, 404, {"error": "not_found", "path": self.path})

    return AtlasHandler


def serve(host: str = "127.0.0.1", port: int = 8765) -> None:
    Handler = make_handler()
    httpd = ThreadingHTTPServer((host, port), Handler)
    print(f"Atlas listening on http://{host}:{port}/ (Ctrl+C to stop)", file=sys.stderr)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.", file=sys.stderr)
    finally:
        httpd.server_close()
