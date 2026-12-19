import runpy

from main import tokenize, main
import pytest

def test_basic_expression():
    text = 'x = y * 2 + z * 3'
    result = tokenize(text, "test.txt")
    assert result == [
        ('IDENT', 'x', 1, 1),
        ('OP', '=', 1, 3),
        ('IDENT', 'y', 1, 5),
        ('OP', '*', 1, 7),
        ('INT', '2', 1, 9),
        ('OP', '+', 1, 11),
        ('IDENT', 'z', 1, 13),
        ('OP', '*', 1, 15),
        ('INT', '3', 1, 17),
    ]

def test_keywords_and_commets():
    text_1 = '"Hello, World!"'
    text_2 = '# Тут я типо комментарии написал'
    text_3 = 'a == 1'
    text_4 = 'if x == 1 else x == 2, while 2 < 3, for 4 >= 5, def 6 <= 7'
    result_1 = tokenize(text_1, "test.txt")
    result_2 = tokenize(text_2, "test.txt")
    result_3 = tokenize(text_3, "test.txt")
    result_4 = tokenize(text_4, "test.txt")
    assert result_1 == [('STRING', '"Hello, World!"', 1, 1)]
    assert result_2 == []
    assert result_3 == [
        ('IDENT', 'a', 1, 1),
        ('OP', '==', 1, 3),
        ('INT', '1', 1, 6),
    ]
    assert result_4 == [
        ('KEYWORD', 'if', 1, 1),
        ('IDENT', 'x', 1, 4),
        ('OP', '==', 1, 6),
        ('INT', '1', 1, 9),
        ('KEYWORD', 'else', 1, 11),
        ('IDENT', 'x', 1, 16),
        ('OP', '==', 1, 18),
        ('INT', '2', 1, 21),
        ('PUNCT', ',', 1, 22),
        ('KEYWORD', 'while', 1, 24),
        ('INT', '2', 1, 30),
        ('OP', '<', 1, 32),
        ('INT', '3', 1, 34),
        ('PUNCT', ',', 1, 35),
        ('KEYWORD', 'for', 1, 37),
        ('INT', '4', 1, 41),
        ('OP', '>=', 1, 43),
        ('INT', '5', 1, 46),
        ('PUNCT', ',', 1, 47),
        ('KEYWORD', 'def', 1, 49),
        ('INT', '6', 1, 53),
        ('OP', '<=', 1, 55),
        ('INT', '7', 1, 58),
    ]

def test_float():
    text_5 = '5 / 2 = 2.5'
    result = tokenize(text_5, "test.txt")
    assert result == [
        ('INT', '5', 1, 1),
        ('OP', '/', 1, 3),
        ('INT', '2', 1, 5),
        ('OP', '=', 1, 7),
        ('FLOAT', '2.5', 1, 9),
    ]

def test_tabulation():
    text_6 = 'a\t=\tb'
    result = tokenize(text_6, "test.txt")
    assert result == [
        ('IDENT', 'a', 1, 1),
        ('OP', '=', 1, 3),
        ('IDENT', 'b', 1, 5),
    ]

def test_new_line():
    text_7 = 'a = 1\nb = 2'
    result = tokenize(text_7, "test.txt")
    assert result == [
        ('IDENT', 'a', 1, 1),
        ('OP', '=', 1, 3),
        ('INT', '1', 1, 5),
        ('IDENT', 'b', 2, 1),
        ('OP', '=', 2, 3),
        ('INT', '2', 2, 5),
    ]

def test_all_punct_characters():
    text_8 = '()[]{},.:;'
    result = tokenize(text_8, "test.txt")
    assert result == [
        ('PUNCT', '(', 1, 1),
        ('PUNCT', ')', 1, 2),
        ('PUNCT', '[', 1, 3),
        ('PUNCT', ']', 1, 4),
        ('PUNCT', '{', 1, 5),
        ('PUNCT', '}', 1, 6),
        ('PUNCT', ',', 1, 7),
        ('PUNCT', '.', 1, 8),
        ('PUNCT', ':', 1, 9),
        ('PUNCT', ';', 1, 10),
    ]

def test_endless_string():
    text_9 = '"Hello, World!'
    with pytest.raises(SystemExit):
        tokenize(text_9, "text.txt")

def test_unexpected_character():
    text_10 = 'a = 1 @ & b'
    with pytest.raises(SystemExit):
        tokenize(text_10, "text.txt")

def test_main(monkeypatch, tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("x = 1", encoding="utf-8")
    monkeypatch.setattr('sys.argv', ['main.py', str(file)])
    main()

def test_main_no_args(monkeypatch):
    monkeypatch.setattr('sys.argv', ['main.py'])
    with pytest.raises(SystemExit): main()
        # tokenize(file.read_text(encoding='utf-8'), str(file))
        # main()

def test_run_as_script(monkeypatch):
    monkeypatch.setattr('sys.argv', ['main,py'])
    with pytest.raises(SystemExit):
        runpy.run_path('main.py', run_name="__main__")