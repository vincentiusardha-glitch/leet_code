# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1785.Minimum%20Elements%20to%20Add%20to%20Form%20a%20Given%20Sum


class Solution:
    def minElements(self, nums: list[int], limit: int, goal: int) -> int:
        d = abs(sum(nums) - goal)
        return (d + limit - 1) // limit

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minElements([1, -1, 1], 3, -4) == 2
        assert self.minElements([1, -10, 9, 1], 100, 0) == 1
