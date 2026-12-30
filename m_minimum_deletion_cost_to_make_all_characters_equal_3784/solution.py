# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3784.Minimum%20Deletion%20Cost%20to%20Make%20All%20Characters%20Equal
from collections import defaultdict


class Solution:
    def minCost(self, s: str, cost: list[int]) -> int:
        tot = 0
        g = defaultdict(int)
        for c, v in zip(s, cost):
            tot += v
            g[c] += v
        return min(tot - x for x in g.values())

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(|Sigma|)

        assert self.minCost('aabaac', [1, 2, 3, 4, 1, 10]) == 11
        assert self.minCost('abc', [10, 5, 8]) == 13
        assert self.minCost('zzzzz', [67, 67, 67, 67, 67]) == 0
