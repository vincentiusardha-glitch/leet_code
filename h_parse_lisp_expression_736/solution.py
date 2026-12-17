class Solution:
    def evaluate(self, expression: str) -> int:
        tokens = expression.replace("(", "( ").replace(")", " )").split()
        i = 0

        def parse(env: dict[str, int]) -> int:
            nonlocal i
            token = tokens[i]
            i += 1
            if token != "(":
                return env[token] if token[0].isalpha() else int(token)
            op = tokens[i]
            i += 1
            if op == "let":
                local = env.copy()
                while tokens[i][0].isalpha() and tokens[i + 1] != ")":
                    name = tokens[i]
                    i += 1
                    local[name] = parse(local)
                value = parse(local)
            else:
                a, b = parse(env), parse(env)
                value = a + b if op == "add" else a * b
            i += 1
            return value

        return parse({})

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.evaluate("(let x 2 (mult x (let x 3 (add x 1))))") == 8
        assert self.evaluate("(let x 3 x (add x 1) x)") == 4
        assert self.evaluate("(add -2 5)") == 3
