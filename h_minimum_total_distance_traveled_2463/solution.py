# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2463.Minimum%20Total%20Distance%20Traveled
from math import inf
from functools import cache


class Solution:
    def minimumTotalDistance(self, robot: list[int], factory: list[list[int]]) -> int:
        @cache
        def dfs(i, j):
            if i == len(robot):
                return 0
            if j == len(factory):
                return inf
            ans = dfs(i, j + 1)
            t = 0
            for k in range(factory[j][1]):
                if i + k == len(robot):
                    break
                t += abs(robot[i + k] - factory[j][0])
                ans = min(ans, t + dfs(i + k + 1, j + 1))
            return ans

        robot.sort()
        factory.sort()
        ans = dfs(0, 0)
        dfs.cache_clear()
        return ans

    def run(self):
        # Time Complexity: O(m*n^2)
        # Space Complexity: O(m*n)

        assert self.minimumTotalDistance([0, 4, 6], [[2, 2], [6, 2]]) == 4
        assert self.minimumTotalDistance([1, -1], [[-2, 1], [2, 1]]) == 2
