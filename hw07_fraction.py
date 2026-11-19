"""
Д.З. Оголосити клас для роботи з раціональними дробами Fraction зі складом:
чисельник та знаменник. Реалізувати ініціалізатор ("конструктор") із перевіркою
знаменника на ненульове значення. Додати скріншоти результатів випробування.
"""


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


def main() -> None:
    f1 = Fraction(3, 4)
    print(f"f1 = {f1}; чисельник {f1.numerator}, знаменник {f1.denominator}")
    print(f"f2 = {Fraction(5)} (знаменник за замовчуванням)")
    print(f"repr: {Fraction(2, 7)!r}")
    try:
        Fraction(1, 0)
    except ValueError as err:
        print(f"Fraction(1, 0) -> ValueError: {err}")


if __name__ == "__main__":
    main()
