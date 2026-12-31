# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4122.Earliest%20Signal%20Activation%20Times
from heapq import heappop, heappush


class Solution:
    def earliestActivationTimes(self, n: int, edges: list[list[int]], requiredSignals: list[int]) -> list[int]:
        graph = [[] for _ in range(n)]
        for u, v, delay in edges:
            graph[u].append((v, delay))
        navirelomu = (n, edges, requiredSignals)
        remaining = navirelomu[2].copy()
        remaining[0] = 1
        times = [-1] * n
        queue = [(0, 0)]
        while queue:
            time, u = heappop(queue)
            if times[u] != -1:
                continue
            remaining[u] -= 1
            if remaining[u] == 0:
                times[u] = time
                for v, delay in graph[u]:
                    heappush(queue, (time + delay, v))
        return times

    def run(self):
        # Time Complexity: O(n+m·log(m))
        # Space Complexity: O(n+m)

        assert self.earliestActivationTimes(3, [[0, 1, 1], [0, 2, 1]], [1, 1, 2]) == [0, 1, -1]
        assert self.earliestActivationTimes(4, [[0, 1, 1], [0, 2, 1], [1, 3, 2], [2, 3, 2]], [3, 1, 1, 2]) == [0, 1, 1, 3]
        assert self.earliestActivationTimes(4, [[0, 1, 2], [1, 2, 3], [0, 2, 5], [2, 3, 1]], [3, 1, 2, 1]) == [0, 2, 5, 6]
        assert self.earliestActivationTimes(4, [[0, 1, 2], [1, 0, 1], [1, 2, 1], [2, 3, 1], [3, 2, 1]], [3, 1, 2, 1]) == [0, 2, -1, -1]
