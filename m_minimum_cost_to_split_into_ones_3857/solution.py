# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3857.Minimum%20Cost%20to%20Split%20into%20Ones


class Solution:
    def minCost(self, n: int) -> int:
        return n * (n - 1) // 2

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.minCost(3) == 3
        assert self.minCost(4) == 6
