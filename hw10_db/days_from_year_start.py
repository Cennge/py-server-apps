"""
Д.З. Реалізувати взаємодію з користувачем: користувач вводить дату, вона
передається до запиту БД (на визначення кількості днів від початку року).
Виводиться повідомлення про кількість днів.
Виконати попередню перевірку введених даних.
* визначати дату початку року програмно.

Дата вводиться як ДД.ММ.РРРР або РРРР-ММ-ДД. Порожній рядок завершує роботу.
Кількість днів рахує сам MySQL: DATEDIFF(введена_дата, початок_року).
"""
import json
import sys
from datetime import date, datetime

import mysql.connector

FORMATS = ("%d.%m.%Y", "%Y-%m-%d")
MIN_YEAR, MAX_YEAR = 1000, 9999  # діапазон типу DATE у MySQL


def parse_date(text: str) -> date:
    """Перевірка введення. Кидає ValueError з поясненням для користувача."""
    text = text.strip()
    if not text:
        raise ValueError("рядок порожній")
    for fmt in FORMATS:
        try:
            value = datetime.strptime(text, fmt).date()
        except ValueError:
            continue
        if not MIN_YEAR <= value.year <= MAX_YEAR:
            raise ValueError(f"рік має бути в межах {MIN_YEAR}..{MAX_YEAR}")
        return value
    raise ValueError("очікується дійсна дата у форматі ДД.ММ.РРРР або РРРР-ММ-ДД")


def year_start(value: date) -> date:
    """Початок року програмно: 1 січня того ж року"""
    return date(value.year, 1, 1)


def days_from_year_start(db, value: date) -> int:
    """Запит до БД: скільки днів минуло від початку року до введеної дати"""
    cursor = db.cursor()
    cursor.execute("SELECT DATEDIFF(%s, %s)", (value, year_start(value)))
    (days,) = cursor.fetchone()
    cursor.close()
    return days


def main() -> None:
    with open("db.json", encoding="utf-8") as file:
        db = mysql.connector.connect(**json.load(file))
    try:
        while True:
            try:
                text = input("Введіть дату (ДД.ММ.РРРР), порожній рядок - вихід: ")
            except EOFError:
                break
            if not text.strip():
                break
            try:
                value = parse_date(text)
            except ValueError as err:
                print(f"Помилка введення: {err}")
                continue
            days = days_from_year_start(db, value)
            print(f"{value:%d.%m.%Y}: від початку року ({year_start(value):%d.%m.%Y}) "
                  f"минуло {days} дн., це {days + 1}-й день року")
    finally:
        db.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
