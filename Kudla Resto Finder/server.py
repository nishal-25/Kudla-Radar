from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"


class SiteHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        clean_path = unquote(urlsplit(path).path)
        if clean_path == "/manus-routes.json":
            return str(PUBLIC / "manus-routes.json")
        if clean_path.startswith("/images/"):
            return str(PUBLIC / clean_path.lstrip("/"))
        return str(ROOT / clean_path.lstrip("/"))


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 3000), SiteHandler).serve_forever()
