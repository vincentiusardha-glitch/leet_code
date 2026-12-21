# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1262.Greatest%20Sum%20Divisible%20by%20Three
from math import inf


class Solution:
    def maxSumDivThree(self, nums: list[int]) -> int:
        n = len(nums)
        f = [[-inf] * 3 for _ in range(n + 1)]
        f[0][0] = 0
        for i, x in enumerate(nums, 1):
            for j in range(3):
                f[i][j] = max(f[i - 1][j], f[i - 1][(j - x) % 3] + x)
        return f[n][0]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxSumDivThree([3, 6, 5, 1, 8]) == 18
        assert self.maxSumDivThree([4]) == 0
        assert self.maxSumDivThree([1, 2, 3, 4, 4]) == 12
