# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2039.The%20Time%20When%20the%20Network%20Becomes%20Idle
from collections import defaultdict, deque


class Solution:
    def networkBecomesIdle(self, edges: list[list[int]], patience: list[int]) -> int:
        g = defaultdict(list)
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        q = deque([0])
        vis = {0}
        ans = d = 0
        while q:
            d += 1
            t = d * 2
            for _ in range(len(q)):
                u = q.popleft()
                for v in g[u]:
                    if v not in vis:
                        vis.add(v)
                        q.append(v)
                        ans = max(ans, (t - 1) // patience[v] * patience[v] + t + 1)
        return ans

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(n+m)

        assert self.networkBecomesIdle([[0, 1], [1, 2]], [0, 2, 1]) == 8
        assert self.networkBecomesIdle([[0, 1], [0, 2], [1, 2]], [0, 10, 10]) == 3
