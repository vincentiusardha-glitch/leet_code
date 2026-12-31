# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3877.Minimum%20Removals%20to%20Achieve%20Target%20XOR
from math import inf


class Solution:
    def minRemovals(self, nums: list[int], target: int) -> int:
        m = max(nums).bit_length()
        if (1 << m) <= target:
            return -1
        n = len(nums)
        f = [[-inf] * (1 << m) for _ in range(n + 1)]
        f[0][0] = 0
        for i, x in enumerate(nums, 1):
            for j in range(1 << m):
                f[i][j] = max(f[i - 1][j], f[i - 1][j ^ x] + 1)
        if f[n][target] < 0:
            return -1
        return n - f[n][target]

    def run(self):
        # Time Complexity: O(n·2^m)
        # Space Complexity: O(n·2^m)

        assert self.minRemovals([1, 2, 3], 2) == 1
        assert self.minRemovals([2, 4], 1) == -1
        assert self.minRemovals([7], 7) == 0
