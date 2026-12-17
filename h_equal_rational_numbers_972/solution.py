from fractions import Fraction


class Solution:
    def isRationalEqual(self, s: str, t: str) -> bool:
        def value(text: str) -> Fraction:
            whole, _, tail = text.partition(".")
            prefix, _, cycle = tail.partition("(")
            scale = 10 ** len(prefix)
            result = Fraction(int(whole)) + Fraction(int(prefix or 0), scale)
            if cycle:
                digits = cycle[:-1]
                result += Fraction(int(digits), scale * (10 ** len(digits) - 1))
            return result

        return value(s) == value(t)

    def run(self):
        # Time Complexity: O(1 for bounded digits)
        # Space Complexity: O(1)

        assert self.isRationalEqual("0.(9)", "1.") == True
        assert self.isRationalEqual("0.5(25)", "0.52(52)") == True
        assert self.isRationalEqual("0.1", "0.(1)") == False
        assert self.isRationalEqual("1", "1.0(0)") == True
