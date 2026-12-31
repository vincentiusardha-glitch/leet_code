# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3789.Minimum%20Cost%20to%20Acquire%20Required%20Items


class Solution:
    def minimumCost(
        self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int
    ) -> int:
        a = need1 * cost1 + need2 * cost2
        b = costBoth * max(need1, need2)
        mn = min(need1, need2)
        c = costBoth * mn + (need1 - mn) * cost1 + (need2 - mn) * cost2
        return min(a, b, c)

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.minimumCost(3, 2, 1, 3, 2) == 3
        assert self.minimumCost(5, 4, 15, 2, 3) == 22
        assert self.minimumCost(5, 4, 15, 0, 0) == 0
