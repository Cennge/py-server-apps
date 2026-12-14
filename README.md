# py-server-apps

Домашні завдання з курсу «Розробка серверних додатків» (Python).

| № | Тема | Файл |
|---|------|------|
| 1 | Вступ: діапазон з консолі | `hw01_range.py` |
| 2 | Функції: `*args` / `**kwargs` | `hw02_variadic.py` |
| 3 | Функціональні вирази: патерн «стратегія» | `hw03_strategy.py` |
| 4 | Винятки | `hw04_exceptions.py` |
| 5 | Робота з файлами: ini з довільними значеннями | `hw05_ini.py` |
| 6 | JSON: журнал запусків | `hw06_runs_log.py` |
| 7 | ООП: клас `Fraction` | `hw07_fraction.py` |
| 8 | ООП: оператор `+` для `Fraction` | `hw08_fraction_add.py` |
| 9 | ORM: курс НБУ на задану дату | `hw09_nbu_rates.py` |
| 10 | Робота з БД: кількість днів від початку року | `hw10_db/` |
| 11 | DAO: таблиця `user_data` | `hw11_dao/` |
| 12 | Вступ до CGI: заголовки запиту | `hw12_cgi_headers/` |
| 13 | Маршрутизація контролерів | `cgi_app/` |
| 14 | Диспетчер доступу: повторені query-параметри -> list | `cgi_app/cgi_request.py` |

Скриншоти результатів - у `screenshots/`.

Залежності: `pip install requests mysql-connector-python`.
БД для ДЗ 11: `python_231` (параметри в `hw11_dao/db.json`).
CGI-проєкт: `python cgi_app/server.py` -> http://127.0.0.1:8231/
