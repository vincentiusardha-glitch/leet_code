# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2919.Minimum%20Increment%20Operations%20to%20Make%20Array%20Beautiful


class Solution:
    def minIncrementOperations(self, nums: list[int], k: int) -> int:
        f = g = h = 0
        for x in nums:
            f, g, h = g, h, min(f, g, h) + max(k - x, 0)
        return min(f, g, h)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minIncrementOperations([2, 3, 0, 0, 2], 4) == 3
        assert self.minIncrementOperations([0, 1, 3, 3], 5) == 2
        assert self.minIncrementOperations([1, 1, 2], 1) == 0
