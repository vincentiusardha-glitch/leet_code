# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2263.Make%20Array%20Non-decreasing%20or%20Non-increasing
from math import inf


class Solution:
    def convertArray(self, nums: list[int]) -> int:
        def solve(nums):
            n = len(nums)
            f = [[0] * 1001 for _ in range(n + 1)]
            for i, x in enumerate(nums, 1):
                mi = inf
                for j in range(1001):
                    if mi > f[i - 1][j]:
                        mi = f[i - 1][j]
                    f[i][j] = mi + abs(x - j)
            return min(f[n])

        return min(solve(nums), solve(nums[::-1]))

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.convertArray([3, 2, 4, 5, 0]) == 4
        assert self.convertArray([2, 2, 3, 4]) == 0
        assert self.convertArray([0]) == 0
