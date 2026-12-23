# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1674.Minimum%20Moves%20to%20Make%20Array%20Complementary
from itertools import accumulate


class Solution:
    def minMoves(self, nums: list[int], limit: int) -> int:
        d = [0] * (2 * limit + 2)
        n = len(nums)
        for i in range(n // 2):
            x, y = nums[i], nums[-i - 1]
            if x > y:
                x, y = y, x
            d[2] += 2
            d[x + 1] -= 2
            d[x + 1] += 1
            d[x + y] -= 1
            d[x + y + 1] += 1
            d[y + limit + 1] -= 1
            d[y + limit + 1] += 2
        return min(accumulate(d[2:]))

    def run(self):
        # Time Complexity: O(n + limit)
        # Space Complexity: O(n + limit)

        assert self.minMoves([1, 2, 4, 3], 4) == 1
        assert self.minMoves([1, 2, 2, 1], 2) == 2
        assert self.minMoves([1, 2, 1, 2], 2) == 0
