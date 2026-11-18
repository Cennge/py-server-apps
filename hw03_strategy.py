"""
Д.З. Реалізувати роботу патерну "стратегія":
- створити додаткові алгоритми розрахунку середнього значення
  (принаймні середнього геометричного)
- реалізувати функцію min_strategy, яка визначає, який з алгоритмів (стратегій)
  дає мінімальне значення на однаковому масиві даних і повертає індекс
  алгоритму в кортежі, а також саме середнє значення.
"""
import math

mean_arithmetic = lambda xs: sum(xs) / len(xs)
mean_geometric = lambda xs: math.prod(xs) ** (1 / len(xs))
mean_harmonic = lambda xs: len(xs) / sum(1 / x for x in xs)
mean_quadratic = lambda xs: math.sqrt(sum(x * x for x in xs) / len(xs))

# у lambda немає власного імені - даємо його для зрозумілого виводу
for _name, _f in list(globals().items()):
    if _name.startswith("mean_") and callable(_f):
        _f.__name__ = _name


def min_strategy(strategies: tuple, data: tuple) -> tuple[int, float]:
    """(індекс стратегії з мінімальним результатом, сам результат)"""
    values = [strategy(data) for strategy in strategies]
    index = values.index(min(values))
    return index, values[index]


def main() -> None:
    strategies = (mean_arithmetic, mean_geometric, mean_harmonic, mean_quadratic)
    data = (1, 2, 3, 4, 5, 6, 7, 8)
    for s in strategies:
        print(f"{s.__name__:<16} {s(data):.4f}")
    index, value = min_strategy(strategies, data)
    print(f"Мінімум дає стратегія #{index} ({strategies[index].__name__}): {value:.4f}")
    print("Кортеж:", (index, value))


if __name__ == "__main__":
    main()
