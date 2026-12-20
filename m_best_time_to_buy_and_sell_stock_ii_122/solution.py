# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0122.Best%20Time%20to%20Buy%20and%20Sell%20Stock%20II
from itertools import pairwise


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        return sum(max(0, b - a) for a, b in pairwise(prices))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxProfit([7, 1, 5, 3, 6, 4]) == 7
        assert self.maxProfit([1, 2, 3, 4, 5]) == 4
        assert self.maxProfit([7, 6, 4, 3, 1]) == 0
