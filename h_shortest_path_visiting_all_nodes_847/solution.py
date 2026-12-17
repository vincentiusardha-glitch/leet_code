from collections import Counter, defaultdict, deque


class Solution:
    def shortestPathLength(self, graph: list[list[int]]) -> int:
        n = len(graph)
        seen = {(i, 1 << i) for i in range(n)}
        queue = deque((i, mask, 0) for i, mask in seen)
        while queue:
            node, mask, d = queue.popleft()
            if mask == (1 << n) - 1:
                return d
            for j in graph[node]:
                state = (j, mask | (1 << j))
                if state not in seen:
                    seen.add(state)
                    queue.append((*state, d + 1))
        return -1

    def run(self):
        # Time Complexity: O((n+E) * 2^n)
        # Space Complexity: O(n * 2^n)

        assert self.shortestPathLength([[1, 2, 3], [0], [0], [0]]) == 4
        assert self.shortestPathLength([[]]) == 0
        assert self.shortestPathLength([[1], [0, 2], [1]]) == 2
