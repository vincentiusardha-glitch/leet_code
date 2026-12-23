# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2033.Minimum%20Operations%20to%20Make%20a%20Uni-Value%20Grid


class Solution:
    def minOperations(self, grid: list[list[int]], x: int) -> int:
        nums = []
        mod = grid[0][0] % x
        for row in grid:
            for v in row:
                if v % x != mod:
                    return -1
                nums.append(v)
        nums.sort()
        mid = nums[len(nums) >> 1]
        return sum(abs(v - mid) // x for v in nums)

    def run(self):
        # Time Complexity: O(mnlog(mn))
        # Space Complexity: O(mn)

        assert self.minOperations([[2, 4], [6, 8]], 2) == 4
        assert self.minOperations([[1, 5], [2, 3]], 1) == 5
        assert self.minOperations([[1, 2], [3, 4]], 2) == -1
