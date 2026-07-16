"""
Recursive-descent arithmetic expression evaluator.

Grammar:
    expr   := term (('+' | '-') term)*
    term   := factor (('*' | '/') factor)*
    factor := NUMBER | '(' expr ')' | '-' factor
"""


class Parser:
    def __init__(self, text: str):
        self.src = text
        self.pos = 0

    def parse(self) -> float:
        result = self._expr()
        self._skip_ws()
        if self.pos != len(self.src):
            raise ValueError(f"Unexpected character at position {self.pos}")
        return result

    def _skip_ws(self):
        while self.pos < len(self.src) and self.src[self.pos].isspace():
            self.pos += 1

    def _peek(self):
        self._skip_ws()
        return self.src[self.pos] if self.pos < len(self.src) else ""

    def _consume(self):
        self._skip_ws()
        ch = self.src[self.pos] if self.pos < len(self.src) else ""
        self.pos += 1
        return ch

    def _expr(self):
        value = self._term()
        while True:
            c = self._peek()
            if c == "+":
                self._consume()
                value += self._term()
            elif c == "-":
                self._consume()
                value -= self._term()
            else:
                break
        return value

    def _term(self):
        value = self._factor()
        while True:
            c = self._peek()
            if c == "*":
                self._consume()
                value *= self._factor()
            elif c == "/":
                self._consume()
                divisor = self._factor()
                if divisor == 0:
                    raise ZeroDivisionError("Division by zero")
                value /= divisor
            else:
                break
        return value

    def _factor(self):
        c = self._peek()
        if c == "-":
            self._consume()
            return -self._factor()
        if c == "(":
            self._consume()
            value = self._expr()
            if self._consume() != ")":
                raise ValueError("Expected ')'")
            return value
        return self._number()

    def _number(self):
        self._skip_ws()
        start = self.pos
        while self.pos < len(self.src) and (self.src[self.pos].isdigit() or self.src[self.pos] == "."):
            self.pos += 1
        if start == self.pos:
            raise ValueError(f"Expected number at position {self.pos}")
        return float(self.src[start:self.pos])


if __name__ == "__main__":
    expressions = [
        "3 + 4 * 2",
        "(1 + 2) * (3 + 4)",
        "10 / (5 - 5)",
        "-3 + 4",
    ]
    for expr in expressions:
        try:
            print(f"{expr} = {Parser(expr).parse()}")
        except Exception as e:
            print(f"{expr} -> Error: {e}")
