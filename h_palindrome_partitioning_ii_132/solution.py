class Solution:
    def minCut(self, s: str) -> int:
        cuts = list(range(-1, len(s)))
        for center in range(len(s)):
            for right in (center, center + 1):
                left = center
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    cuts[right + 1] = min(cuts[right + 1], cuts[left] + 1)
                    left -= 1
                    right += 1
        return cuts[-1]

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.minCut("aab") == 1
        assert self.minCut("abba") == 0
        assert self.minCut("abc") == 2
        assert self.minCut("abacdc") == 1
