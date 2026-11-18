"""
Д.З. Описати варіадичну функцію з прийомом як позиційних, так і іменованих
аргументів. Якщо серед іменованих аргументів є "name", то вивести Hello, name.
Серед позиційних аргументів підрахувати суму числових даних (інші ігнорувати),
також вивести результат.
"""


def greet_and_sum(*args, **kwargs) -> None:
    if "name" in kwargs:
        print(f"Hello, {kwargs['name']}")
    # bool - підклас int, але числовими даними його не вважаємо
    total = sum(a for a in args if isinstance(a, (int, float)) and not isinstance(a, bool))
    print(f"Сума числових даних: {total}")


def main() -> None:
    greet_and_sum(1, 2.5, "text", True, None, [3], 10, name="Denys")
    greet_and_sum("a", "b")
    greet_and_sum(5, 5, city="Odesa")


if __name__ == "__main__":
    main()
