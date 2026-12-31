# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3331.Find%20Subtree%20Sizes%20After%20Changes
from collections import defaultdict


class Solution:
    def findSubtreeSizes(self, parent: list[int], s: str) -> list[int]:
        def dfs(i: int, fa: int):
            ans[i] = 1
            d[s[i]].append(i)
            for j in g[i]:
                dfs(j, i)
            k = fa
            if len(d[s[i]]) > 1:
                k = d[s[i]][-2]
            if k != -1:
                ans[k] += ans[i]
            d[s[i]].pop()

        n = len(s)
        g = [[] for _ in range(n)]
        for i in range(1, n):
            g[parent[i]].append(i)
        d = defaultdict(list)
        ans = [0] * n
        dfs(0, -1)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findSubtreeSizes([-1, 0, 0, 1, 1, 1], 'abaabc') == [6, 3, 1, 1, 1, 1]
        assert self.findSubtreeSizes([-1, 0, 4, 0, 1], 'abbba') == [5, 2, 1, 1, 1]
