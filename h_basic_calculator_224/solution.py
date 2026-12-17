class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        total = number = 0
        sign = 1
        for c in s:
            if c.isdigit():
                number = 10 * number + int(c)
            elif c in "+-":
                total += sign * number
                number = 0
                sign = 1 if c == "+" else -1
            elif c == "(":
                stack.append((total, sign))
                total, sign = 0, 1
            elif c == ")":
                outer, factor = stack.pop()
                total = outer + factor * (total + sign * number)
                number = 0
        return total + sign * number

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.calculate("1 - (2+3)") == -4
        assert self.calculate("-(3-5)") == 2
        assert self.calculate("12-(4-(1+2))+6") == 17
