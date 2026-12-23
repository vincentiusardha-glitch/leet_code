# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2008.Maximum%20Earnings%20From%20Taxi
from functools import cache
from bisect import bisect_left


class Solution:
    def maxTaxiEarnings(self, n: int, rides: list[list[int]]) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= len(rides):
                return 0
            st, ed, tip = rides[i]
            j = bisect_left(rides, ed, lo=i + 1, key=lambda x: x[0])
            return max(dfs(i + 1), dfs(j) + ed - st + tip)

        rides.sort()
        return dfs(0)

    def run(self):
        # Time Complexity: O(mlog(m))
        # Space Complexity: O(m)

        assert self.maxTaxiEarnings(5, [[2, 5, 4], [1, 5, 1]]) == 7
        assert self.maxTaxiEarnings(20, [[1, 6, 1], [3, 10, 2], [10, 12, 3], [11, 12, 2], [12, 15, 2], [13, 18, 1]]) == 20
