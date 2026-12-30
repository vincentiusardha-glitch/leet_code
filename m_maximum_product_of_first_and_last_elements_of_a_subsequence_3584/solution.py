# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3584.Maximum%20Product%20of%20First%20and%20Last%20Elements%20of%20a%20Subsequence
from math import inf


class Solution:
    def maximumProduct(self, nums: list[int], m: int) -> int:
        ans = mx = -inf
        mi = inf
        for i in range(m - 1, len(nums)):
            x = nums[i]
            y = nums[i - m + 1]
            mi = min(mi, y)
            mx = max(mx, y)
            ans = max(ans, x * mi, x * mx)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maximumProduct([-1, -9, 2, 3, -2, -3, 1], 1) == 81
        assert self.maximumProduct([1, 3, -5, 5, 6, -4], 3) == 20
        assert self.maximumProduct([2, -1, 2, -6, 5, 2, -5, 7], 2) == 35
