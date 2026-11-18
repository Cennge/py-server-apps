"""
Д.З. Реалізувати можливість включення до ini файлу довільних даних, наприклад
паролів, які не мають обмежень на перелік символів (окрім \\n): пробіл, ":", "#",
";" тощо. Впровадити можливість коментарів символом ";".

Правила формату:
  ; коментар      - рядок, що починається з ";" (після пропусків), ігнорується
  ключ = значення - ключ до першого "=", значення - УСЕ, що після "=" (без одного
                    пробілу-розділювача) до кінця рядка, як є. Тому ":", "#", ";"
                    та пробіли на краях у значенні не потребують ні лапок, ні екранування.
"""


def parse_ini(text: str) -> dict[str, str]:
    result = {}
    for line in text.split("\n"):
        line = line.rstrip("\r")
        if not line.strip() or line.lstrip().startswith(";"):
            continue
        key, sep, value = line.partition("=")
        if not sep:
            continue
        result[key.strip()] = value[1:] if value.startswith(" ") else value
    return result


def dump_ini(data: dict[str, str]) -> str:
    lines = []
    for key, value in data.items():
        value = str(value)
        if "\n" in value or "\r" in value or "=" in key or "\n" in key:
            raise ValueError(f"Символ нового рядка / '=' у ключі недопустимий: {key!r}")
        lines.append(f"{key} = {value}")
    return "\n".join(lines) + "\n"


def read_ini(filename: str) -> dict[str, str] | None:
    try:
        with open(filename, encoding="utf-8", newline="") as file:
            return parse_ini(file.read())
    except OSError as err:
        print(f"read_ini: {err}")
        return None


def write_ini(filename: str, data: dict[str, str]) -> bool:
    try:
        with open(filename, "w", encoding="utf-8", newline="") as file:
            file.write(dump_ini(data))
        return True
    except (OSError, ValueError) as err:
        print(f"write_ini: {err}")
        return False


SAMPLE = """; Приклад конфігурації
; коментар починається з крапки з комою

host = localhost
port = 3306
simple   = SimplePass123
spaces   =   spaces on edges  
colons   = user:secret:pass:999
hashes   = c#sharp#key#hash
semicol  = code;stmt;end;
equals   = a=b=c
quotes   = say "hi" and 'bye'
all_spec = ::##;; secret! ;;##::
"""


def main() -> None:
    with open("data_sample.ini", "w", encoding="utf-8", newline="") as file:
        file.write(SAMPLE)
    config = read_ini("data_sample.ini")
    for key, value in config.items():
        print(f"{key:<10} = [{value}]")
    write_ini("data_saved.ini", config)
    print("Збережене і прочитане збігається:", read_ini("data_saved.ini") == config)


if __name__ == "__main__":
    main()
