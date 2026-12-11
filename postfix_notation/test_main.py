import pytest

from main import (
	apply_binary,
	apply_tilde,
	clean_number,
	evaluate,
	main,
	parse_number,
)

@pytest.mark.parametrize(
	"expression, expected",
	[
		("2 3 +", 5),
		("10 4 -", 6),
		("3 5 *", 15),
		("6 2 /", 3),
		("5 2 /", 2.5),
		("-3 5 +", 2),
		("42", 42),
	],
)
def test_basic_arithmetic(expression, expected):
	assert evaluate(expression.split(), verbose=False) == expected

@pytest.mark.parametrize(
	"expression, expected", 
	[
		("10 3 ~",7),
		("3 10 ~", 7),
		("0 5 ~", 25),
		("5 0 ~", 25),
		("0 0 ~", 0),
		("3 0 4 ~ 2 ~", 47),
		("2 2 + 4 - 4 ~ 2 3 * +", 22),
	],
)
def test_tilde_operator_and_example(expression, expected):
	assert evaluate(expression.split(), verbose=False) == expected

def test_empty_expression():
	with pytest.raises(ValueError, match="Пустое выражение"):
		evaluate([], verbose=False)

def test_not_enough_operands_binary():
	with pytest.raises(ValueError, match="Недостаточно операндов для операции '\\+'"):
		apply_binary("+", [5])

def test_not_enough_operands_tilde():
	with pytest.raises(ValueError, match="Недостаточно операндов для операции '~'"):
		apply_tilde([5])

def test_division_by_zero():
	with pytest.raises(ValueError, match="Деление на ноль"):
		evaluate(["10", "0", "/"], verbose=False)

def test_unknown_token():
	with pytest.raises(ValueError, match="Неизвестный токен"):
		parse_number("abc")

def test_too_many_values_left_in_stack():
	with pytest.raises(ValueError, match="в стеке осталось 2 значений"):
		evaluate(["2", "3", "4", "+"], verbose=False)

def test_clean_number():
	assert clean_number(3.0) == 3
	assert isinstance(clean_number(3.0), int)
	assert clean_number(2.5) == 2.5
	assert isinstance(clean_number(2.5), float)
	assert clean_number(7) == 7

def test_verbose_step_output(capsys):
	result = evaluate(["2", "3", "+"], verbose=True)
	captured = capsys.readouterr().out 
	assert result == 5
	assert "Шаг 1 (2): [2]" in captured
	assert "Шаг 2 (3): [2, 3]" in captured
	assert "Шаг 3 (+): [5]" in captured


def test_main_single_string_arg(capsys):
	exit_code = main(["3 0 4 ~ 2 ~"])
	captured = capsys.readouterr().out
	assert exit_code == 0
	assert "3 0 4 ~ 2 ~ = 47" in captured

def test_main_multiple_args(capsys):
	exit_code = main(["2", "2", "+", "4", "-", "4", "~", "2", "3", "*", "+"])
	captured = capsys.readouterr().out
	assert exit_code == 0
	assert "2 2 + 4 - 4 ~ 2 3 * + = 22" in captured


def test_main_no_args(capsys):
	exit_code = main([])
	captured = capsys.readouterr().out
	assert exit_code == 1
	assert "Вы не передали выражение" in captured

def test_main_invalid_expression(capsys):
	exit_code = main(["10 0 /"])
	captured = capsys.readouterr().out
	assert exit_code == 1
	assert "Ошибка при вычислении:" in captured