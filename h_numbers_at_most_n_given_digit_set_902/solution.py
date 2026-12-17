class Solution:
    def atMostNGivenDigitSet(self, digits: list[str], n: int) -> int:
        text = str(n)
        base = len(digits)
        total = sum(base**k for k in range(1, len(text)))
        for i, c in enumerate(text):
            total += sum(d < c for d in digits) * base ** (len(text) - i - 1)
            if c not in digits:
                return total
        return total + 1

    def run(self):
        # Time Complexity: O(len(digits) * log(n+1))
        # Space Complexity: O(log(n+1))

        assert self.atMostNGivenDigitSet(["1", "3", "5", "7"], 100) == 20
        assert self.atMostNGivenDigitSet(["4"], 3) == 0
        assert self.atMostNGivenDigitSet(["1"], 11) == 2
