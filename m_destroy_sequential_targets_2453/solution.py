# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2453.Destroy%20Sequential%20Targets
from collections import Counter


class Solution:
    def destroyTargets(self, nums: list[int], space: int) -> int:
        cnt = Counter(v % space for v in nums)
        ans = mx = 0
        for v in nums:
            t = cnt[v % space]
            if t > mx or (t == mx and v < ans):
                ans = v
                mx = t
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.destroyTargets([3, 7, 8, 1, 1, 5], 2) == 1
        assert self.destroyTargets([1, 3, 5, 2, 4, 6], 2) == 1
        assert self.destroyTargets([6, 2, 5], 100) == 2
