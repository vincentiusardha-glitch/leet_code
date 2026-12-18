# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1815.Maximum%20Number%20of%20Groups%20Getting%20Fresh%20Donuts
from functools import cache


class Solution:
    def maxHappyGroups(self, batchSize: int, groups: list[int]) -> int:
        @cache
        def dfs(state, mod):
            res = 0
            x = int(mod == 0)
            for i in range(1, batchSize):
                if state >> (i * 5) & 31:
                    t = dfs(state - (1 << (i * 5)), (mod + i) % batchSize)
                    res = max(res, t + x)
            return res

        state = ans = 0
        for v in groups:
            i = v % batchSize
            ans += i == 0
            if i:
                state += 1 << (i * 5)
        ans += dfs(state, 0)
        return ans

    def run(self):
        # Time Complexity: O(n*b^b)
        # Space Complexity: O(b^b)

        assert self.maxHappyGroups(3, [1, 2, 3, 4, 5, 6]) == 4
        assert self.maxHappyGroups(4, [1, 3, 2, 5, 2, 2, 1, 6]) == 4
