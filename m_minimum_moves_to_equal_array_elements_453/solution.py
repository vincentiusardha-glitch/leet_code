# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0453.Minimum%20Moves%20to%20Equal%20Array%20Elements


class Solution:
    def minMoves(self, nums: list[int]) -> int:
        return sum(nums) - min(nums) * len(nums)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minMoves([1, 2, 3]) == 3
        assert self.minMoves([1, 1, 1]) == 0
