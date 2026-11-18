"""
Д.З. Забезпечити введення з консолі величин початку та кінця діапазону,
вивести усі числа з діапазону включно з межами.
Приклади: 1 5 > 1 2 3 4 5;  5 1 > 5 4 3 2 1;  5 5 > 5
"""


def inclusive_range(start: int, end: int) -> range:
    # крок залежить від напрямку, +/-1 робить кінець діапазону включеним
    step = 1 if start <= end else -1
    return range(start, end + step, step)


def main() -> None:
    try:
        start, end = map(int, input("Початок і кінець діапазону через пробіл: ").split())
    except ValueError:
        print("Потрібно ввести два цілих числа")
        return
    print(*inclusive_range(start, end))


if __name__ == "__main__":
    main()
