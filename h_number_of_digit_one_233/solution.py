class Solution:
    def countDigitOne(self, n: int) -> int:
        place = 1
        total = 0
        while place <= n:
            high, rest = divmod(n, 10 * place)
            total += high * place + min(place, max(0, rest - place + 1))
            place *= 10
        return total

    def run(self):
        # Time Complexity: O(log(n+1))
        # Space Complexity: O(1)

        assert self.countDigitOne(13) == 6
        assert self.countDigitOne(0) == 0
        assert self.countDigitOne(100) == 21
        assert self.countDigitOne(11) == 4
