from heapq import heappush, heappop, heapify


class Solution:
    def reachableNodes(self, edges: list[list[int]], maxMoves: int, n: int) -> int:
        graph = [[] for _ in range(n)]
        for u, v, c in edges:
            graph[u].append((v, c + 1))
            graph[v].append((u, c + 1))
        dist = [maxMoves + 1] * n
        dist[0] = 0
        heap = [(0, 0)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            for v, w in graph[u]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heappush(heap, (d + w, v))
        left = [max(0, maxMoves - d) for d in dist]
        return sum(d <= maxMoves for d in dist) + sum(
            min(c, left[u] + left[v]) for u, v, c in edges
        )

    def run(self):
        # Time Complexity: O((n+E) log(n+1))
        # Space Complexity: O(n+E)

        assert self.reachableNodes([[0, 1, 3]], 2, 2) == 3
        assert self.reachableNodes([], 4, 3) == 1
        assert self.reachableNodes([[0, 1, 10], [0, 2, 1], [1, 2, 2]], 6, 3) == 13
