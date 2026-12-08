"""
Дані запиту, які Диспетчер доступу передає контролерам.

Д.З. (Маршрутизація контролерів): вилучити з CgiRequest дані про рядок запиту,
оскільки в ньому передається токен перевірки диспетчера доступу.
Поле 'env' замінено на 'headers' (за результатами попередніх ДЗ: заголовки
у традиційному стилі Cache-Control: max-age=0).
Сирий QUERY_STRING у запит не потрапляє; контролери бачать лише розібрані
query_params, з яких токен диспетчера вже вилучено.
"""
from dataclasses import asdict, dataclass, field

HEADER_PREFIX = "HTTP_"
TOKEN_PARAM = "access-token"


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
    query_params: dict[str, str] = field(default_factory=dict)

    @classmethod
    def from_env(cls, env: dict[str, str]) -> "CgiRequest":
        """Будує запит зі змінних оточення CGI; сам env далі не зберігається"""
        headers = {header_name(k): v for k, v in env.items() if k.startswith(HEADER_PREFIX)}
        path = env.get("REQUEST_URI", "/").split("?", 1)[0]

        query_params = {}
        for part in env.get("QUERY_STRING", "").split("&"):
            key, sep, value = part.partition("=")
            if sep and key != TOKEN_PARAM:       # токен диспетчера контролерам не потрібен
                query_params[key] = value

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
