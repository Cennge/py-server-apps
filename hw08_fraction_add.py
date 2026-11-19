"""
Д.З. Реалізувати оператор "+" для класу Fraction (попереднє ДЗ): передбачити
можливість додавання інших дробів, а також цілих чисел, кортежів та лістів
з 2 елементів, dict з полями numerator, denominator.
"""
import math


class Fraction:
    def __init__(self, numerator: int = 0, denominator: int = 1):
        if denominator == 0:
            raise ValueError("Знаменник не може дорівнювати нулю")
        self.numerator = numerator
        self.denominator = denominator

    def __str__(self) -> str:
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self) -> str:
        return f"Fraction({self.numerator}, {self.denominator})"

    @staticmethod
    def _coerce(other) -> "Fraction":
        """Перетворює доданок будь-якого підтримуваного типу на Fraction"""
        if isinstance(other, Fraction):
            return other
        if isinstance(other, bool):
            raise TypeError("bool не підтримується")
        if isinstance(other, int):
            return Fraction(other)
        if isinstance(other, (tuple, list)):
            if len(other) != 2 or not all(isinstance(x, int) for x in other):
                raise TypeError("tuple/list має містити рівно 2 цілих числа")
            return Fraction(*other)
        if isinstance(other, dict):
            try:
                return Fraction(other["numerator"], other["denominator"])
            except KeyError as err:
                raise TypeError(f"dict без поля {err}") from None
        raise TypeError(f"Непідтримуваний тип: {type(other).__name__}")

    def __add__(self, other) -> "Fraction":
        try:
            o = self._coerce(other)
        except TypeError:
            return NotImplemented
        n = self.numerator * o.denominator + o.numerator * self.denominator
        d = self.denominator * o.denominator
        g = math.gcd(n, d) or 1
        if d < 0:          # знак живе у чисельнику
            g = -g
        return Fraction(n // g, d // g)

    __radd__ = __add__     # 3 + Fraction(...)


def main() -> None:
    f = Fraction(1, 2)
    print("f =", f)
    print("f + Fraction(1, 3)          =", f + Fraction(1, 3))
    print("f + 2                       =", f + 2)
    print("3 + f                       =", 3 + f)
    print("f + (1, 4)                  =", f + (1, 4))
    print("f + [2, 3]                  =", f + [2, 3])
    print("f + {numerator:1, denominator:6} =", f + {"numerator": 1, "denominator": 6})
    for bad in ((1, 2, 3), [1, 0], {"x": 5}, "1/2", 1.5):
        try:
            print(f"f + {bad!r} =", f + bad)
        except (TypeError, ValueError) as err:
            print(f"f + {bad!r} -> {type(err).__name__}: {err}")


if __name__ == "__main__":
    main()
