# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1377.Frog%20Position%20After%20T%20Seconds
from collections import defaultdict, deque


class Solution:
    def frogPosition(
        self, n: int, edges: list[list[int]], t: int, target: int
    ) -> float:
        g = defaultdict(list)
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        q = deque([(1, 1.0)])
        vis = [False] * (n + 1)
        vis[1] = True
        while q and t >= 0:
            for _ in range(len(q)):
                u, p = q.popleft()
                cnt = len(g[u]) - int(u != 1)
                if u == target:
                    return p if cnt * t == 0 else 0
                for v in g[u]:
                    if not vis[v]:
                        vis[v] = True
                        q.append((v, p / cnt))
            t -= 1
        return 0

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert (
            abs(
                self.frogPosition(
                    7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 2, 4
                )
                - 0.16666666666666666
            )
            < 1e-5
        )
        assert (
            abs(
                self.frogPosition(
                    7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 1, 7
                )
                - 0.3333333333333333
            )
            < 1e-5
        )
