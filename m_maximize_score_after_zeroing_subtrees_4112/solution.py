# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4112.Maximize%20Score%20After%20Zeroing%20Subtrees
from math import inf


class Solution:
    def maxScore(self, parent: list[int], op: list[int], score: list[int]) -> int:
        def dfs(i: int) -> int:
            if not g[i]:
                return score[i]
            tot = score[i]
            mn = inf
            for j in g[i]:
                t = dfs(j)
                mn = min(mn, t)
                tot += t
            if op[i] == 0:
                return tot - min(0, mn)
            return tot - mn

        n = len(parent)
        g = [[] for _ in range(n)]
        for i in range(1, n):
            g[parent[i]].append(i)
        return dfs(0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxScore([-1, 0, 0, 0, 1, 2, 3, 3], [1, 1, 0, 0, 1, 1, 0, 1], [5, 6, 1, 2, 3, 2, 3, -3]) == 16
        assert self.maxScore([-1, 0, 0], [0, 0, 0], [1, 2, 3]) == 6
        assert self.maxScore([-1], [1], [-10]) == -10
