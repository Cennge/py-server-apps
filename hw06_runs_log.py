"""
Д.З. Створити програму, яка зберігає інформацію про свої попередні запуски:
при кожному запуску зчитується файл-логер, оновлюються дані, записуються назад.
Після запуску видається журнал попередніх запусків:
1 2026-11-09 10:00:03
2 2026-11-10 11:01:13
Формат збереження - JSON.
"""
import json
from datetime import datetime

LOG_FILE = "runs.json"


def load_runs(filename: str) -> list[dict]:
    try:
        with open(filename, encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []   # немає файлу або він пошкоджений - починаємо журнал заново


def save_runs(filename: str, runs: list[dict]) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(runs, file, indent=4, ensure_ascii=False)


def main() -> None:
    runs = load_runs(LOG_FILE)
    runs.append({"id": len(runs) + 1, "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})
    save_runs(LOG_FILE, runs)
    for run in runs:
        print(run["id"], run["time"])


if __name__ == "__main__":
    main()
