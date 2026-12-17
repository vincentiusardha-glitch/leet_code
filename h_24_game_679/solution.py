from fractions import Fraction


class Solution:
    def judgePoint24(self, cards: list[int]) -> bool:
        def possible(values: list[Fraction]) -> bool:
            if len(values) == 1:
                return values[0] == 24
            for i, a in enumerate(values):
                for j in range(i):
                    b = values[j]
                    rest = [v for k, v in enumerate(values) if k not in (i, j)]
                    options = {a + b, a - b, b - a, a * b}
                    if a:
                        options.add(b / a)
                    if b:
                        options.add(a / b)
                    if any(possible(rest + [v]) for v in options):
                        return True
            return False

        return possible(list(map(Fraction, cards)))

    def run(self):
        # Time Complexity: O(1 for four cards)
        # Space Complexity: O(1 for four cards)

        assert self.judgePoint24([4, 1, 8, 7]) == True
        assert self.judgePoint24([1, 1, 1, 1]) == False
        assert self.judgePoint24([3, 3, 8, 8]) == True
