# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3419.Minimize%20the%20Maximum%20Edge%20Weight%20of%20Graph
from heapq import heappop, heappush


class Solution:
    def minMaxWeight(self, n: int, edges: list[list[int]], threshold: int) -> int:
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[v].append((u, w))
        seen = set()
        heap = [(0, 0)]
        answer = 0
        while heap:
            w, u = heappop(heap)
            if u in seen:
                continue
            seen.add(u)
            answer = max(answer, w)
            for v, cost in graph[u]:
                if v not in seen:
                    heappush(heap, (cost, v))
        return answer if len(seen) == n else -1

    def run(self):
        # Time Complexity: O((V+E)*log(E+2))
        # Space Complexity: O(V+E)

        assert self.minMaxWeight(5, [[1, 0, 1], [2, 0, 2], [3, 0, 1], [4, 3, 1], [2, 1, 1]], 2) == 1
        assert self.minMaxWeight(5, [[0, 1, 1], [0, 2, 2], [0, 3, 1], [0, 4, 1], [1, 2, 1], [1, 4, 1]], 1) == -1
        assert self.minMaxWeight(5, [[1, 2, 1], [1, 3, 3], [1, 4, 5], [2, 3, 2], [3, 4, 2], [4, 0, 1]], 1) == 2
        assert self.minMaxWeight(5, [[1, 2, 1], [1, 3, 3], [1, 4, 5], [2, 3, 2], [4, 0, 1]], 1) == -1
