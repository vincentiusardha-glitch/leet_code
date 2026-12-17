# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1406.Stone%20Game%20III
from math import inf
from functools import cache


class Solution:
    def stoneGameIII(self, stoneValue: list[int]) -> str:
        @cache
        def dfs(i: int) -> int:
            if i >= len(stoneValue):
                return 0
            ans = -inf
            s = 0
            for j in range(i, i + 3):
                if j >= len(stoneValue):
                    break
                s += stoneValue[j]
                ans = max(ans, s - dfs(j + 1))
            return ans

        res = dfs(0)
        if res == 0:
            return "Tie"
        return "Alice" if res > 0 else "Bob"

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.stoneGameIII([1, 2, 3, 7]) == "Bob"
        assert self.stoneGameIII([1, 2, 3, -9]) == "Alice"
        assert self.stoneGameIII([1, 2, 3, 6]) == "Tie"
