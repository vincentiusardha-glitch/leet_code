# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2606.Find%20the%20Substring%20With%20Maximum%20Cost


class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: list[int]) -> int:
        d = {c: v for c, v in zip(chars, vals)}
        ans = tot = mi = 0
        for c in s:
            v = d.get(c, ord(c) - ord('a') + 1)
            tot += v
            ans = max(ans, tot - mi)
            mi = min(mi, tot)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(C)

        assert self.maximumCostSubstring('adaa', 'd', [-1000]) == 2
        assert self.maximumCostSubstring('abc', 'abc', [-1, -1, -1]) == 0
