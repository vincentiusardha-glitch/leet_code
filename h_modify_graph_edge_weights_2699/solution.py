# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2699.Modify%20Graph%20Edge%20Weights


class Solution:
    def modifiedGraphEdges(
        self, n: int, edges: list[list[int]], source: int, destination: int, target: int
    ) -> list[list[int]]:
        def dijkstra(edges: list[list[int]]) -> int:
            g = [[inf] * n for _ in range(n)]
            for a, b, w in edges:
                if w == -1:
                    continue
                g[a][b] = g[b][a] = w
            dist = [inf] * n
            dist[source] = 0
            vis = [False] * n
            for _ in range(n):
                k = -1
                for j in range(n):
                    if not vis[j] and (k == -1 or dist[k] > dist[j]):
                        k = j
                vis[k] = True
                for j in range(n):
                    dist[j] = min(dist[j], dist[k] + g[k][j])
            return dist[destination]

        inf = 2 * 10**9
        d = dijkstra(edges)
        if d < target:
            return []
        ok = d == target
        for e in edges:
            if e[2] > 0:
                continue
            if ok:
                e[2] = inf
                continue
            e[2] = 1
            d = dijkstra(edges)
            if d <= target:
                ok = True
                e[2] += target - d
        return edges if ok else []

    def run(self):
        # Time Complexity: O(m*n^2)
        # Space Complexity: O(n^2)

        edges = self.modifiedGraphEdges(
            5, [[4, 1, -1], [2, 0, -1], [0, 3, -1], [4, 3, -1]], 0, 1, 5
        )
        weights = {(u, v): w for u, v, w in edges}
        assert set(weights) == {(4, 1), (2, 0), (0, 3), (4, 3)}
        assert all(1 <= w <= 2 * 10**9 for w in weights.values())
        assert weights[0, 3] + weights[4, 3] + weights[4, 1] == 5
        assert self.modifiedGraphEdges(3, [[0, 1, -1], [0, 2, 5]], 0, 2, 6) == []
