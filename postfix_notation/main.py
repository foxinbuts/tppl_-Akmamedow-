import operator
import sys
from typing import List, Union

Number = Union[int, float]

BINARY_OPS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def clean_number(value: Number) -> Number:
    """Преобразует целое float (например, 3.0) в int (3)."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def parse_number(token: str) -> Number:
    """Преобразует строковый токен в число или выбрасывает понятную ошибку."""
    try:
        value = float(token)
    except ValueError as exc:
        raise ValueError(
            f"Неизвестный токен: {token!r}. Ожидалось число или оператор (+, -, *, /, ~)."
        ) from exc
    return clean_number(value)


def apply_binary(op: str, stack: List[Number]) -> None:
    """Применяет бинарную арифметическую операцию к двум верхним элементам стека."""
    if len(stack) < 2:
        raise ValueError(
            f"Недостаточно операндов для операции '{op}'. В стеке сейчас: {stack}"
        )
    b = stack.pop()  # правый операнд
    a = stack.pop()  # левый операнд
    if op == "/" and b == 0:
        raise ValueError(f"Деление на ноль ({a} / 0) невозможно.")
    result = BINARY_OPS[op](a, b)
    stack.append(clean_number(result))


def apply_tilde(stack: List[Number]) -> None:
    """Применяет специальный оператор '~'."""
    if len(stack) < 2:
        raise ValueError(
            f"Недостаточно операндов для операции '~'. В стеке сейчас: {stack}"
        )
    b = stack.pop()
    a = stack.pop()
    if a != 0 and b != 0:
        stack.append(clean_number(abs(a - b)))
    else:
        total = sum(stack) + a + b
        stack.clear()
        stack.append(clean_number(total ** 2))


def evaluate(tokens: List[str], verbose: bool = True) -> Number:
    """Вычисляет выражение в постфиксной нотации и при verbose=True печатает стек на каждом шаге."""
    if not tokens:
        raise ValueError(
            "Пустое выражение. Передайте хотя бы одно число, например: '2 2 +'"
        )

    stack: List[Number] = []
    for step, token in enumerate(tokens, start=1):
        if token in BINARY_OPS:
            apply_binary(token, stack)
        elif token == "~":
            apply_tilde(stack)
        else:
            stack.append(parse_number(token))

        if verbose:
            print(f"Шаг {step} ({token}): {stack}")

    if len(stack) != 1:
        raise ValueError(
            f"Некорректное выражение: в стеке осталось {len(stack)} значений {stack}. "
            "Возможно, пропущен оператор."
        )

    return stack[0]


def main(argv: List[str] | None = None) -> int:
    """Точка входа для запуска из командной строки."""
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print(
            "Вы не передали выражение. "
            'Пример запуска: python main.py "3 0 4 ~ 2 ~"'
        )
        return 1

    expression = " ".join(args).strip()
    try:
        result = evaluate(expression.split(), verbose=True)
        print(f"{expression} = {result}")
        return 0
    except ValueError as err:
        print(f"Ошибка при вычислении: {err}")
        return 1


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())