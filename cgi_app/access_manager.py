#!C:/Python312/python.exe
"""
Диспетчер доступу (Access Manager): єдина точка входу, на яку .htaccess
переадресовує усі запити, у т.ч. до статичних ресурсів.
Статика віддається напряму, решта - внутрішня маршрутизація до контролерів:
  /user/action/5 -> controllers/user_controller.py :: UserController.action
"""
import importlib
import io
import json
import os
import sys

from cgi_request import CgiRequest

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, "utf-8")
sys.stdin = io.TextIOWrapper(sys.stdin.buffer, "utf-8")
BASE = os.path.dirname(os.path.abspath(__file__))

MEDIA_TYPES = {
    ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
    ".js": "text/javascript", ".css": "text/css", ".html": "text/html",
}


def write(status: str | None, content_type: str, body: bytes) -> None:
    head = (f"Status: {status}\r\n" if status else "") + f"Content-Type: {content_type}\r\n\r\n"
    sys.stdout.buffer.write(head.encode() + body)
    sys.stdout.buffer.flush()


def serve_static(path: str) -> bool:
    ext = os.path.splitext(path)[1].lower()
    if ext not in MEDIA_TYPES:
        return False
    full = os.path.normpath(os.path.join(BASE, "static", path.lstrip("/")))
    if not full.startswith(os.path.join(BASE, "static")) or not os.path.isfile(full):
        return False
    with open(full, "rb") as file:
        write(None, MEDIA_TYPES[ext], file.read())
    return True


def dispatch(request: CgiRequest):
    module = importlib.import_module(f"controllers.{request.controller}_controller")
    controller = getattr(module, f"{request.controller.capitalize()}Controller")(request)
    handler = getattr(controller, request.path_action or f"do_{request.method.lower()}", None)
    if handler is None:
        raise LookupError(request.path)
    return handler()


def main() -> None:
    request = CgiRequest.from_env(dict(os.environ))   # env далі не передається
    if ".." in request.path:
        write("403 Forbidden", "text/plain", b"Forbidden")
        return
    if serve_static(request.path):
        return
    try:
        result = dispatch(request)
    except Exception:
        with open(os.path.join(BASE, "views", "am.html"), "rb") as file:
            write("404 Not Found", "text/html; charset=utf-8", file.read())
        return
    if isinstance(result, (dict, list)):
        write(None, "application/json; charset=utf-8", json.dumps(result, ensure_ascii=False, indent=4).encode())
    else:
        write(None, "text/html; charset=utf-8", str(result).encode())


if __name__ == "__main__":
    main()
