"""
Дані запиту, які Диспетчер доступу передає контролерам.

Д.З. (Маршрутизація контролерів): вилучити з CgiRequest дані про рядок запиту,
оскільки в ньому передається токен перевірки диспетчера доступу.
Поле 'env' замінено на 'headers' (за результатами попередніх ДЗ: заголовки
у традиційному стилі Cache-Control: max-age=0).

Д.З. (Диспетчер доступу): удосконалити роботу з query params: передбачити
можливість формування масиву (list) за умови дублювання ключа параметру:
?x=10&x=20&y=30  ->  x:[10,20], y:30
Поодинокий ключ лишається рядком, повторений стає списком у порядку появи.
Сирий QUERY_STRING у запит не потрапляє; контролери бачать лише розібрані
query_params, з яких токен диспетчера вже вилучено.
"""
from dataclasses import asdict, dataclass, field
from urllib.parse import unquote_plus

HEADER_PREFIX = "HTTP_"
TOKEN_PARAM = "access-token"


def parse_query(query_string: str) -> dict[str, str | list[str]]:
    """Розбирає рядок запиту. Повторений ключ -> list, поодинокий -> str.

    Токен диспетчера (access-token) вилучається. Ключі й значення декодуються
    (%XX, +). Параметри без '=' ігноруються.
    """
    params: dict[str, str | list[str]] = {}
    for part in query_string.split("&"):
        key, sep, value = part.partition("=")
        key, value = unquote_plus(key), unquote_plus(value)
        if not sep or key == TOKEN_PARAM:        # токен диспетчера контролерам не потрібен
            continue
        if key not in params:
            params[key] = value
        elif isinstance(params[key], list):
            params[key].append(value)
        else:                                     # другий раз той самий ключ: str -> list
            params[key] = [params[key], value]
    return params


def header_name(env_key: str) -> str:
    return "-".join(w.capitalize() for w in env_key[len(HEADER_PREFIX):].split("_"))


@dataclass
class CgiRequest:
    method: str = "GET"
    path: str = "/"
    path_parts: list[str] = field(default_factory=list)
    controller: str = "home"
    path_action: str | None = None
    path_id: str | None = None
    headers: dict[str, str] = field(default_factory=dict)
    query_params: dict[str, str | list[str]] = field(default_factory=dict)

    @classmethod
    def from_env(cls, env: dict[str, str]) -> "CgiRequest":
        """Будує запит зі змінних оточення CGI; сам env далі не зберігається"""
        headers = {header_name(k): v for k, v in env.items() if k.startswith(HEADER_PREFIX)}
        path = env.get("REQUEST_URI", "/").split("?", 1)[0]

        query_params = parse_query(env.get("QUERY_STRING", ""))

        parts = [p for p in path.split("/", 3) if p]
        return cls(
            method=env.get("REQUEST_METHOD", "GET"),
            path=path,
            path_parts=parts,
            controller=parts[0] if parts else "home",
            path_action=parts[1] if len(parts) > 1 else None,
            path_id=parts[2] if len(parts) > 2 else None,
            headers=headers,
            query_params=query_params,
        )

    def to_dict(self) -> dict:
        return asdict(self)
