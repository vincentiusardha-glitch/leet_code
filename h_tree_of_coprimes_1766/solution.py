# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1766.Tree%20of%20Coprimes
from math import gcd
from collections import defaultdict


class Solution:
    def getCoprimes(self, nums: list[int], edges: list[list[int]]) -> list[int]:
        def dfs(i, fa, depth):
            t = k = -1
            for v in f[nums[i]]:
                stk = stks[v]
                if stk and stk[-1][1] > k:
                    t, k = stk[-1]
            ans[i] = t
            for j in g[i]:
                if j != fa:
                    stks[nums[i]].append((i, depth))
                    dfs(j, i, depth + 1)
                    stks[nums[i]].pop()

        g = defaultdict(list)
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        f = defaultdict(list)
        for i in range(1, 51):
            for j in range(1, 51):
                if gcd(i, j) == 1:
                    f[i].append(j)
        stks = defaultdict(list)
        ans = [-1] * len(nums)
        dfs(0, -1, 0)
        return ans

    def run(self):
        # Time Complexity: O(n*50)
        # Space Complexity: O(n)

        assert self.getCoprimes([2, 3, 3, 2], [[0, 1], [1, 2], [1, 3]]) == [-1, 0, 0, 1]
        assert self.getCoprimes(
            [5, 6, 10, 2, 3, 6, 15], [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]]
        ) == [-1, 0, -1, 0, 0, 0, -1]
