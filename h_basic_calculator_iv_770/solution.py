from collections import Counter, defaultdict, deque


class Solution:
    def basicCalculatorIV(
        self, expression: str, evalvars: list[str], evalints: list[int]
    ) -> list[str]:
        values = dict(zip(evalvars, evalints))
        tokens = expression.replace("(", "( ").replace(")", " )").split()
        precedence = {"+": 1, "-": 1, "*": 2}
        i = 0

        def parse(level: int) -> Counter:
            nonlocal i
            token = tokens[i]
            i += 1
            if token == "(":
                left = parse(1)
                i += 1
            elif token.isdigit():
                left = Counter({(): int(token)})
            elif token in values:
                left = Counter({(): values[token]})
            else:
                left = Counter({(token,): 1})
            while i < len(tokens) and precedence.get(tokens[i], 0) >= level:
                op = tokens[i]
                i += 1
                right = parse(precedence[op] + 1)
                if op == "*":
                    product = Counter()
                    for a, x in left.items():
                        for b, y in right.items():
                            product[tuple(sorted(a + b))] += x * y
                    left = product
                elif op == "+":
                    left.update(right)
                else:
                    left.subtract(right)
            return left

        terms = parse(1)
        return [
            "*".join((str(terms[key]), *key))
            for key in sorted(terms, key=lambda k: (-len(k), k))
            if terms[key]
        ]

    def run(self):
        # Time Complexity: O(T^2 * n^2 log(n+1) for up to T terms per intermediate polynomial)
        # Space Complexity: O(T * n^2)

        assert self.basicCalculatorIV("e + 8 - a + 5", ["e"], [1]) == ["-1*a", "14"]
        assert self.basicCalculatorIV("a - a", [], []) == []
        assert self.basicCalculatorIV("(a + b) * (a - b)", [], []) == [
            "1*a*a",
            "-1*b*b",
        ]
