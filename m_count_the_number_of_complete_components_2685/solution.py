# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2685.Count%20the%20Number%20of%20Complete%20Components
from collections import defaultdict


class Solution:
    def countCompleteComponents(self, n: int, edges: list[list[int]]) -> int:
        def dfs(i: int) -> (int, int):
            vis[i] = True
            x, y = 1, len(g[i])
            for j in g[i]:
                if not vis[j]:
                    a, b = dfs(j)
                    x += a
                    y += b
            return x, y

        g = defaultdict(list)
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        vis = [False] * n
        ans = 0
        for i in range(n):
            if not vis[i]:
                a, b = dfs(i)
                ans += a * (a - 1) == b
        return ans

    def run(self):
        # Time Complexity: O(V+E)
        # Space Complexity: O(V+E)

        assert self.countCompleteComponents(6, [[0, 1], [0, 2], [1, 2], [3, 4]]) == 3
        assert self.countCompleteComponents(6, [[0, 1], [0, 2], [1, 2], [3, 4], [3, 5]]) == 1
