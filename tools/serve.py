"""Local preview server that tells the browser never to cache, so every refresh
shows the latest files. A wrong address gets the site's own "page not found" page
(404.html, or 404-zh.html for a Chinese address), as it will on the real host.

    python tools/serve.py redesign 8081
    python tools/serve.py current-site 8080
"""

import functools
import http.server
import sys
from pathlib import Path


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Expires", "0")
        super().end_headers()

    def send_error(self, code, message=None, explain=None):
        name = "404-zh.html" if "zh" in self.path.split("?")[0] else "404.html"
        page = Path(self.directory) / name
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
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print(f"Serving {folder} at http://localhost:{port}")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
