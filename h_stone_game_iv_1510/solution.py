# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1510.Stone%20Game%20IV
from math import isqrt
from functools import cache


@cache
def dfs(i: int) -> bool:
    if i <= 0:
        return False
    k = isqrt(i)
    return any(not dfs(i - j * j) for j in range(1, k + 1))


class Solution:
    def winnerSquareGame(self, n: int) -> bool:
        return dfs(n)

    def run(self):
        # Time Complexity: O(n*sqrt(n))
        # Space Complexity: O(n)

        assert self.winnerSquareGame(1) is True
        assert self.winnerSquareGame(2) is False
        assert self.winnerSquareGame(4) is True
