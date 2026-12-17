class Solution:
    def minWindow(self, s1: str, s2: str) -> str:
        starts = [-1] * len(s2)
        best = len(s1) + 1
        left = 0
        for i, c in enumerate(s1):
            for j in reversed(range(len(s2))):
                if s2[j] == c:
                    starts[j] = starts[j - 1] if j else i
            if starts[-1] >= 0 and i - starts[-1] + 1 < best:
                left = starts[-1]
                best = i - left + 1
        return s1[left : left + best] if best <= len(s1) else ""

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(len(s2))

        assert self.minWindow("abcdebdde", "bde") == "bcde"
        assert self.minWindow("ab", "ba") == ""
        assert self.minWindow("aaa", "aa") == "aa"
