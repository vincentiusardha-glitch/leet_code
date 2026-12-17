from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        left = start = 0
        best = len(s) + 1
        for right, c in enumerate(s, 1):
            if need[c] > 0:
                missing -= 1
            need[c] -= 1
            while not missing:
                if right - left < best:
                    start, best = left, right - left
                need[s[left]] += 1
                if need[s[left]] > 0:
                    missing += 1
                left += 1
        return s[start : start + best] if best <= len(s) else ""

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(1) for a fixed alphabet

        assert self.minWindow("ADOBECODEBANC", "ABC") == "BANC"
        assert self.minWindow("a", "aa") == ""
        assert self.minWindow("bbaa", "aa") == "aa"
