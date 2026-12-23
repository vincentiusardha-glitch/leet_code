# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1466.Reorder%20Routes%20to%20Make%20All%20Paths%20Lead%20to%20the%20City%20Zero


class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        def dfs(a: int, fa: int) -> int:
            return sum(c + dfs(b, a) for b, c in g[a] if b != fa)

        g = [[] for _ in range(n)]
        for a, b in connections:
            g[a].append((b, 1))
            g[b].append((a, 0))
        return dfs(0, -1)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minReorder(6, [[0, 1], [1, 3], [2, 3], [4, 0], [4, 5]]) == 3
        assert self.minReorder(5, [[1, 0], [1, 2], [3, 2], [3, 4]]) == 2
        assert self.minReorder(3, [[1, 0], [2, 0]]) == 0
