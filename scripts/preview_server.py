"""Private preview of the site on this computer, the way Netlify serves it.

    python -I -B scripts/preview_server.py [port]      (default 5500)

Clean addresses (/pricing serves pricing.html), the redirects and forced 404s in netlify.toml, and 404.html.
Nothing leaves the computer: the contact form is answered here and written to a file in the temp folder (never
emailed), the other /api addresses answer 503, and the visitor counters (Google, Clarity) are taken out of the
page as it is served, so a test never counts as a visitor. The files themselves are not changed.
"""
import json, os, re, sys, tempfile, tomllib
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
FORMS = Path(tempfile.gettempdir()) / "nps-preview-forms.jsonl"
COUNTERS = re.compile(rb"https://(?:www\.googletagmanager\.com/gtag/js|www\.clarity\.ms/tag/)")


def rules():
    return tomllib.loads((ROOT / "netlify.toml").read_text(encoding="utf-8")).get("redirects", [])


def match(rule, path):
    src = rule["from"]
    if src.endswith("/*"):
        return path.startswith(src[:-1]) or path == src[:-2]
    return path.rstrip("/") == src.rstrip("/") if src != "/" else path == "/"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def _file(self, path):
        """The file an address opens, or None. Never outside the site, never a hidden file."""
        rel = unquote(path).lstrip("/")
        if any(p.startswith(".") for p in Path(rel).parts):
            return None
        base = (ROOT / rel).resolve()
        if base != ROOT and ROOT not in base.parents:
            return None
        tries = [base / "index.html"] if rel == "" or rel.endswith("/") else [base, base.with_name(base.name + ".html"), base / "index.html"]
        return next((t for t in tries if t.is_file()), None)

    def _send(self, status, body, ctype):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _serve(self, file, status=200):
        body = file.read_bytes()
        ctype = self.guess_type(str(file))
        if file.suffix == ".html":
            body, ctype = COUNTERS.sub(b"/__no-counter", body), "text/html; charset=utf-8"
        self._send(status, body, ctype)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/__no-counter" or path.startswith("/__no-counter"):
            return self._send(200, b"", "text/javascript")
        file = self._file(path)
        for r in rules():
            if match(r, path) and (r.get("force") or not file):
                status, to = r.get("status", 301), r["to"]
                if status in (301, 302, 307, 308):
                    self.send_response(status)
                    self.send_header("Location", to)
                    self.send_header("Content-Length", "0")
                    return self.end_headers()
                if status == 404:
                    return self._serve(ROOT / "404.html", 404)
                return self._send(503, b'{"error":"not in the preview"}', "application/json")
        return self._serve(file) if file else self._serve(ROOT / "404.html", 404)

    do_HEAD = do_GET

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if urlsplit(self.path).path != "/api/contact":
            return self._send(503, b'{"error":"not in the preview"}', "application/json")
        try:
            data = json.loads(raw)
        except ValueError:
            return self._send(400, b'{"error":"invalid_json"}', "application/json")
        with FORMS.open("a", encoding="utf-8") as f:
            f.write(json.dumps(data, ensure_ascii=False) + "\n")
        self._send(200, b'{"ok":true}', "application/json")


class Server(ThreadingHTTPServer):
    request_queue_size = 256  # several browsers at once; the default of 5 refuses connections
    daemon_threads = True


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5500
    print(f"http://localhost:{port}  (test forms go to {FORMS})", flush=True)
    Server(("127.0.0.1", port), Handler).serve_forever()
