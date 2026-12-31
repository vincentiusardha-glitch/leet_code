# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3301.Maximize%20the%20Total%20Height%20of%20Unique%20Towers
from math import inf


class Solution:
    def maximumTotalSum(self, maximumHeight: list[int]) -> int:
        maximumHeight.sort()
        ans, mx = 0, inf
        for x in maximumHeight[::-1]:
            x = min(x, mx - 1)
            if x <= 0:
                return -1
            ans += x
            mx = x
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.maximumTotalSum([2, 3, 4, 3]) == 10
        assert self.maximumTotalSum([15, 10]) == 25
        assert self.maximumTotalSum([2, 2, 1]) == -1
