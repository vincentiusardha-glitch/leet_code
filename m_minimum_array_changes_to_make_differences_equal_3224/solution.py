# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3224.Minimum%20Array%20Changes%20to%20Make%20Differences%20Equal
from itertools import accumulate


class Solution:
    def minChanges(self, nums: list[int], k: int) -> int:
        d = [0] * (k + 2)
        n = len(nums)
        for i in range(n // 2):
            x, y = nums[i], nums[-i - 1]
            if x > y:
                x, y = y, x
            d[0] += 1
            d[y - x] -= 1
            d[y - x + 1] += 1
            d[max(y, k - x) + 1] -= 1
            d[max(y, k - x) + 1] += 2
        return min(accumulate(d))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minChanges([1, 0, 1, 2, 4, 3], 4) == 2
        assert self.minChanges([0, 1, 2, 3, 3, 6, 5, 4], 6) == 2
