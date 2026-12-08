#!C:/Python312/python.exe
"""
Д.З. CGI: вилучити зі змінних оточення дані про заголовки запиту: вони всі
починаються з префіксу HTTP_, далі слідує заголовок в стилі UPPER_CASE та його
значення. Реалізувати відображення лише заголовків у традиційному стилі
Cache-Control: max-age=0

Скрипт працює і як справжній CGI (Apache виставляє змінні оточення),
і як локальний сервер для перевірки: python headers_cgi.py -> http://127.0.0.1:8231/
"""
import html
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

HEADER_PREFIX = "HTTP_"


def header_name(env_key: str) -> str:
    """HTTP_CACHE_CONTROL -> Cache-Control"""
    return "-".join(word.capitalize() for word in env_key[len(HEADER_PREFIX):].split("_"))


def extract_headers(env: dict[str, str]) -> dict[str, str]:
    """Лише заголовки запиту з оточення, у традиційному стилі"""
    return {header_name(k): v for k, v in env.items() if k.startswith(HEADER_PREFIX)}


def render(env: dict[str, str]) -> str:
    return "<br>\n".join(f"{html.escape(k)}: {html.escape(v)}" for k, v in extract_headers(env).items())


def run_cgi() -> None:
    sys.stdout.buffer.write(b"Content-Type: text/html; charset=utf-8\r\n\r\n")
    sys.stdout.buffer.write(render(dict(os.environ)).encode("utf-8"))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        # емулюємо те, що робить CGI-сервер: заголовки запиту -> змінні HTTP_*
        env = {HEADER_PREFIX + k.upper().replace("-", "_"): v for k, v in self.headers.items()}
        body = render(env).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args) -> None:
        pass


if __name__ == "__main__":
    if "REQUEST_METHOD" in os.environ:
        run_cgi()
    else:
        print("http://127.0.0.1:8231/")
        HTTPServer(("127.0.0.1", 8231), Handler).serve_forever()
