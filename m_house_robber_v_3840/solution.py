# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3840.House%20Robber%20V


class Solution:
    def rob(self, nums: list[int], colors: list[int]) -> int:
        n = len(nums)
        f, g = 0, nums[0]
        for i in range(1, n):
            if colors[i - 1] == colors[i]:
                f, g = max(f, g), f + nums[i]
            else:
                f, g = max(f, g), max(f, g) + nums[i]
        return max(f, g)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.rob([1, 4, 3, 5], [1, 1, 2, 2]) == 9
        assert self.rob([3, 1, 2, 4], [2, 3, 2, 2]) == 8
        assert self.rob([10, 1, 3, 9], [1, 1, 1, 2]) == 22
