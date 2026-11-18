"""
Д.З. Винятки у Python: скласти перелік найбільш вживаних помилок (винятків),
сформувати UI на консолі з пропозицією створити у програмі заданий тип винятку.
За вибором користувача сформувати виняткову ситуацію та її оброблення:
> Виберіть тип винятку:  > 1 TypeError  > 2 ValueError  > 3 OSError ...  > 0 Exit
> 2
> У програмі оброблено ValueError
"""

# кожен виняток провокується реальною помилкою, а не простим raise
def _type_error():     return 1 + "1"
def _value_error():    return int("abc")
def _os_error():       return open("/no/such/dir/file.txt")
def _index_error():    return [1, 2, 3][10]
def _key_error():      return {"a": 1}["b"]
def _zero_division():  return 1 / 0
def _attribute_error(): return None.missing
def _import_error():   import no_such_module_231

CASES = {
    "1": (TypeError, _type_error),
    "2": (ValueError, _value_error),
    "3": (OSError, _os_error),
    "4": (IndexError, _index_error),
    "5": (KeyError, _key_error),
    "6": (ZeroDivisionError, _zero_division),
    "7": (AttributeError, _attribute_error),
    "8": (ImportError, _import_error),
}


def demo(exc_type: type, trigger) -> None:
    try:
        trigger()
    except exc_type as err:
        print(f"У програмі оброблено {exc_type.__name__}: {err}")


def main() -> None:
    while True:
        print("\nВиберіть тип винятку:")
        for key, (exc_type, _) in CASES.items():
            print(f"{key} {exc_type.__name__}")
        print("0 Exit")
        choice = input("> ").strip()
        if choice == "0":
            break
        if choice in CASES:
            demo(*CASES[choice])
        else:
            print("Невірний вибір")


if __name__ == "__main__":
    main()
