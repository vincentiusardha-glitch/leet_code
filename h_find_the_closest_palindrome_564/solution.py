class Solution:
    def nearestPalindromic(self, n: str) -> str:
        size = len(n)
        value = int(n)
        prefix = int(n[: (size + 1) // 2])
        candidates = {10 ** (size - 1) - 1, 10**size + 1}
        for x in (prefix - 1, prefix, prefix + 1):
            text = str(x)
            candidates.add(int(text + text[::-1][size % 2 :]))
        candidates.discard(value)
        return str(min(candidates, key=lambda x: (abs(x - value), x)))

    def run(self):
        # Time Complexity: O(d) digit work for bounded 18-digit input
        # Space Complexity: O(d)

        assert self.nearestPalindromic("123") == "121"
        assert self.nearestPalindromic("1") == "0"
        assert self.nearestPalindromic("99") == "101"
        assert self.nearestPalindromic("1000") == "999"
        assert self.nearestPalindromic("121") == "111"
        assert self.nearestPalindromic("11") == "9"
