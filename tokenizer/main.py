import sys


def tokenize(text, filename):
    pos = 0
    line = 1
    col = 1
    tokens = []
    KEYWORDS = {'if', 'else', 'while', 'return','for', 'def'}

    while pos < len(text):
        if text[pos] in (' ', '\t'):
            pos += 1
            col += 1
        elif text[pos] == '\n':
            pos += 1
            line += 1
            col = 1
        elif text[pos] == '#':
            while pos < len(text) and text[pos] != '\n':
                pos += 1
        elif text[pos].isalpha() or text[pos] == '_':
            start_pos = pos
            start_col = col
            while pos < len(text) and (text[pos].isalnum() or text[pos] == '_'):
                pos += 1
                col += 1
            value = text[start_pos:pos]
            token_type = 'KEYWORD' if value in KEYWORDS else 'IDENT'
            tokens.append((token_type, value, line, start_col))

        elif text[pos].isdigit():
            start_pos = pos
            start_col = col
            while pos < len(text) and text[pos].isdigit():
                pos += 1
                col += 1
            token_type = 'INT'
            if pos + 1 < len(text) and text[pos] == '.' and text[pos + 1].isdigit():
                token_type = 'FLOAT'
                pos += 1
                col += 1
                while pos < len(text) and text[pos].isdigit():
                    pos += 1
                    col += 1
            value = text[start_pos:pos]
            tokens.append((token_type, value, line, start_col))
        elif text[pos] == '"':
            start_pos = pos
            start_col = col
            pos += 1
            col += 1
            while pos < len(text) and text[pos] != '"':
                pos += 1
                col += 1
            if pos >= len(text):
                print(f"{filename}:{line}:{start_col}: lexical: незакрытая строковая константа")
                sys.exit(1)
            pos += 1
            col += 1
            value = text[start_pos:pos]
            tokens.append(('STRING', value, line, start_col))
        elif text[pos:pos +2] in ('==', '<=', '>='):
            tokens.append(('OP', text[pos:pos + 2], line, col))
            pos += 2
            col += 2
        elif text[pos] in ('+', '-', '*', '/', '=', '<', '>'):
            tokens.append(("OP", text[pos], line, col))
            pos += 1
            col += 1
        elif text[pos] in ('(', ')', '{', '}', '[', ']', ',', '.', ';', ':'):
            tokens.append(("PUNCT", text[pos], line, col))
            pos += 1
            col += 1
        else:
            print(f"{filename}:{line}:{col}: lexical: неожиданный символ '{text[pos]}'")
            sys.exit(1)
    return tokens

def main():
    if len(sys.argv) != 2:
        print("Правильно будет так: python main.py <имя_файла>")
        sys.exit(1)

    filename = sys.argv[1]
    with open(filename, 'r', encoding="utf-8") as f:
        text = f.read()

    for token_type, value, line, col in tokenize(text, filename):
        print(f"{token_type}, {value}, {line}:{col}")

if __name__ == "__main__":
    main() 