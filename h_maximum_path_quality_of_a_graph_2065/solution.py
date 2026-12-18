# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2065.Maximum%20Path%20Quality%20of%20a%20Graph


class Solution:
    def maximalPathQuality(
        self, values: list[int], edges: list[list[int]], maxTime: int
    ) -> int:
        def dfs(u: int, cost: int, value: int):
            if u == 0:
                nonlocal ans
                ans = max(ans, value)
            for v, t in g[u]:
                if cost + t <= maxTime:
                    if vis[v]:
                        dfs(v, cost + t, value)
                    else:
                        vis[v] = True
                        dfs(v, cost + t, value + values[v])
                        vis[v] = False

        n = len(values)
        g = [[] for _ in range(n)]
        for u, v, t in edges:
            g[u].append((v, t))
            g[v].append((u, t))
        vis = [False] * n
        vis[0] = True
        ans = 0
        dfs(0, 0, values[0])
        return ans

    def run(self):
        # Time Complexity: O(4^t)
        # Space Complexity: O(n+e+t)

        assert (
            self.maximalPathQuality(
                [0, 32, 10, 43], [[0, 1, 10], [1, 2, 15], [0, 3, 10]], 49
            )
            == 75
        )
        assert (
            self.maximalPathQuality(
                [5, 10, 15, 20], [[0, 1, 10], [1, 2, 10], [0, 3, 10]], 30
            )
            == 25
        )
        assert (
            self.maximalPathQuality(
                [1, 2, 3, 4], [[0, 1, 10], [1, 2, 11], [2, 3, 12], [1, 3, 13]], 50
            )
            == 7
        )
