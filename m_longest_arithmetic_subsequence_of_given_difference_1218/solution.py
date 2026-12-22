# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1218.Longest%20Arithmetic%20Subsequence%20of%20Given%20Difference
from collections import defaultdict


class Solution:
    def longestSubsequence(self, arr: list[int], difference: int) -> int:
        f = defaultdict(int)
        for x in arr:
            f[x] = f[x - difference] + 1
        return max(f.values())

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.longestSubsequence([1, 2, 3, 4], 1) == 4
        assert self.longestSubsequence([1, 3, 5, 7], 1) == 1
        assert self.longestSubsequence([1, 5, 7, 8, 5, 3, 4, 2, 1], -2) == 4
