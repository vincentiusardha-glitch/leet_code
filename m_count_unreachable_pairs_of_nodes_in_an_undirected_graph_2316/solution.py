# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2316.Count%20Unreachable%20Pairs%20of%20Nodes%20in%20an%20Undirected%20Graph


class Solution:
    def countPairs(self, n: int, edges: list[list[int]]) -> int:
        def dfs(i: int) -> int:
            if vis[i]:
                return 0
            vis[i] = True
            return 1 + sum(dfs(j) for j in g[i])

        g = [[] for _ in range(n)]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        vis = [False] * n
        ans = s = 0
        for i in range(n):
            t = dfs(i)
            ans += s * t
            s += t
        return ans

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(n+m)

        assert self.countPairs(3, [[0, 1], [0, 2], [1, 2]]) == 0
        assert self.countPairs(7, [[0, 2], [0, 5], [2, 4], [1, 6], [5, 4]]) == 14
