# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2246.Longest%20Path%20With%20Different%20Adjacent%20Characters
from collections import defaultdict


class Solution:
    def longestPath(self, parent: list[int], s: str) -> int:
        def dfs(i: int) -> int:
            mx = 0
            nonlocal ans
            for j in g[i]:
                x = dfs(j) + 1
                if s[i] != s[j]:
                    ans = max(ans, mx + x)
                    mx = max(mx, x)
            return mx

        g = defaultdict(list)
        for i in range(1, len(parent)):
            g[parent[i]].append(i)
        ans = 0
        dfs(0)
        return ans + 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.longestPath([-1, 0, 0, 1, 1, 2], "abacbe") == 3
        assert self.longestPath([-1, 0, 0, 0], "aabc") == 3
