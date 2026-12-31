"""Local preview server that tells the browser never to cache, so every refresh
shows the latest files. A wrong address gets the site's own "page not found" page
(404.html, at any address and in any language), as it will on the real host.

    python tools/serve.py redesign 8081
    python tools/serve.py current-site 8080
"""

import functools
import http.server
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

# The folder the site is published in, read from the builder. The not-found page links from there, so the preview
# answers under it too, as well as at the root.
BUILDER = Path(__file__).resolve().parent.parent / "content-sources" / "build.py"
PREFIX = urlparse(re.search(r'^SITE = "([^"]+)"', BUILDER.read_text(encoding="utf-8"), re.M)[1]).path


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Expires", "0")
        super().end_headers()

    def translate_path(self, path):
        if path.startswith(PREFIX):
            path = "/" + path[len(PREFIX):]
        return super().translate_path(path)

    def send_error(self, code, message=None, explain=None):
        page = Path(self.directory) / "404.html"
        if code != 404 or not page.is_file():
            return super().send_error(code, message, explain)
        body = page.read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)


def main() -> None:
    folder = sys.argv[1] if len(sys.argv) > 1 else "redesign"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 8081
    handler = functools.partial(NoCacheHandler, directory=folder)
    http.server.ThreadingHTTPServer.request_queue_size = 128  # the default of 5 turns requests away when a page asks for many files at once
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print(f"Serving {folder} at http://localhost:{port}")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
