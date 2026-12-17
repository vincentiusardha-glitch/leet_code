import re


class Solution:
    def calculate(self, s: str) -> int:
        values = []
        ops = []
        priority = {"+": 1, "-": 1, "*": 2, "/": 2, "(": 0}

        def apply() -> None:
            b, a = values.pop(), values.pop()
            op = ops.pop()
            if op == "+":
                values.append(a + b)
            elif op == "-":
                values.append(a - b)
            elif op == "*":
                values.append(a * b)
            else:
                values.append((abs(a) // abs(b)) * (-1 if a * b < 0 else 1))

        for token in re.findall("[0-9]+|[^0-9 ]", s):
            if token.isdigit():
                values.append(int(token))
            elif token == "(":
                ops.append(token)
            elif token == ")":
                while ops[-1] != "(":
                    apply()
                ops.pop()
            else:
                while ops and priority[ops[-1]] >= priority[token]:
                    apply()
                ops.append(token)
        while ops:
            apply()
        return values[-1]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.calculate("2*(5-3)+6/4") == 5
        assert self.calculate("(1-8)/3") == -2
        assert self.calculate("2*(5+5*2)/3+(6/2+8)") == 21
