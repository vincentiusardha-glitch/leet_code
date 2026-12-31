# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4121.Minimum%20Cost%20to%20Make%20All%20Array%20Elements%20Equal
from math import inf


class Solution:
    def minCost(self, nums: list[int]) -> int:
        n = len(nums)
        ans = inf
        l = 0
        for r, x in enumerate(nums):
            if r == n - 1 or x != nums[r + 1]:
                if r > 0 and l < n - 1:
                    ans = min(ans, (l + n - r - 1) * x)
                l = r + 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minCost([1, 2, 3]) == 4
        assert self.minCost([3, 3, 3, 6, 3, 3]) == 9
        assert self.minCost([3, 4, 4, 5, 4, 4, 3]) == 20
