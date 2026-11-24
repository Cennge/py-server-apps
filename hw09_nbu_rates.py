"""
Д.З. Запитати в користувача бажану дату, на яку потрібний курс.
Перевірити, що це дата з минулого.
Використати API https://bank.gov.ua/ua/open-data/api-dev з курсом на задану дату.
Розширити можливість пошуку, включити пошук за скороченою назвою (USD).
"""
from datetime import date, datetime

import requests

API = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"


class NbuRate:
    """Один запис курсу НБУ: {r030, txt, rate, cc, exchangedate}"""

    def __init__(self, data: dict):
        self.r030 = data["r030"]
        self.txt = data["txt"]
        self.rate = data["rate"]
        self.cc = data["cc"]
        self.exchangedate = data["exchangedate"]

    def __str__(self) -> str:
        return f"{self.cc} ({self.txt}): {self.rate:.4f} грн на {self.exchangedate}"


def parse_date(raw: str) -> date | None:
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%Y%m%d"):
        try:
            return datetime.strptime(raw.strip(), fmt).date()
        except ValueError:
            pass
    return None


def ask_past_date() -> date:
    while True:
        d = parse_date(input("Дата курсу (РРРР-ММ-ДД або ДД.ММ.РРРР): "))
        if d is None:
            print("Невірний формат дати")
        elif d >= date.today():
            print("Дата має бути з минулого")
        else:
            return d


def fetch_rates(day: date) -> list[NbuRate]:
    response = requests.get(API, params={"date": day.strftime("%Y%m%d"), "json": ""}, timeout=15)
    response.raise_for_status()
    return [NbuRate(item) for item in response.json()]


def search(rates: list[NbuRate], query: str) -> list[NbuRate]:
    """Пошук за скороченою назвою (USD) або за частиною повної (долар)"""
    q = query.strip().lower()
    return [r for r in rates if q == r.cc.lower() or q in r.txt.lower()]


def main() -> None:
    day = ask_past_date()
    try:
        rates = fetch_rates(day)
    except requests.RequestException as err:
        print(f"Помилка запиту до API НБУ: {err}")
        return
    if not rates:
        print("На цю дату даних немає")
        return
    print(f"Отримано {len(rates)} курсів на {day:%d.%m.%Y}")
    query = input("Валюта (USD або частина назви): ")
    found = search(rates, query) if query.strip() else []
    print(*found, sep="\n") if found else print("Нічого не знайдено")


if __name__ == "__main__":
    main()
