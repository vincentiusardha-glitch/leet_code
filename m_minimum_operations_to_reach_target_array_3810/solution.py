# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3810.Minimum%20Operations%20to%20Reach%20Target%20Array


class Solution:
    def minOperations(self, nums: list[int], target: list[int]) -> int:
        s = {x for x, y in zip(nums, target) if x != y}
        return len(s)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minOperations([1, 2, 3], [2, 1, 3]) == 2
        assert self.minOperations([4, 1, 4], [5, 1, 4]) == 1
        assert self.minOperations([7, 3, 7], [5, 5, 9]) == 2
