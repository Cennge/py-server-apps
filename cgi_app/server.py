"""
Локальний сервер, що замінює Apache: запускає access_manager.py як CGI-процес,
передаючи запит через змінні оточення (як це робить Apache з .htaccess:
до рядка запиту додається access-token=123).
Запуск: python server.py  ->  http://127.0.0.1:8231/
"""
import os
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit

BASE = os.path.dirname(os.path.abspath(__file__))
TOKEN = "access-token=123"


class CgiHandler(BaseHTTPRequestHandler):
    def handle_any(self) -> None:
        query = urlsplit(self.path).query
        env = os.environ.copy()
        for name, value in self.headers.items():
            env["HTTP_" + name.upper().replace("-", "_")] = value
        env["REQUEST_METHOD"] = self.command
        env["REQUEST_URI"] = self.path
        env["QUERY_STRING"] = TOKEN + ("&" + query if query else "")

        size = int(self.headers.get("Content-Length") or 0)
        stdin = self.rfile.read(size) if size else b""
        proc = subprocess.run([sys.executable, "access_manager.py"], cwd=BASE, env=env,
                              input=stdin, capture_output=True)

        head, sep, body = proc.stdout.partition(b"\r\n\r\n")
        if not sep:
            self.send_error(500, "CGI error")
            self.wfile.write(proc.stderr)
            return
        status, headers = 200, []
        for line in head.decode("utf-8", "replace").split("\r\n"):
            key, _, value = line.partition(":")
            if key.lower() == "status":
                status = int(value.split()[0])
            else:
                headers.append((key, value.strip()))
        self.send_response(status)
        for key, value in headers:
            self.send_header(key, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST = handle_any

    def log_message(self, *args) -> None:
        pass


if __name__ == "__main__":
    print("http://127.0.0.1:8231/")
    HTTPServer(("127.0.0.1", 8231), CgiHandler).serve_forever()
