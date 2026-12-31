# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3965.Finish%20Time%20of%20Tasks%20I
from math import inf


class Solution:
    def finishTime(self, n: int, edges: list[list[int]], baseTime: list[int]) -> int:
        def dfs(i: int) -> int:
            if not g[i]:
                return baseTime[i]
            earliest, latest = inf, -inf
            for j in g[i]:
                a = dfs(j)
                earliest = min(earliest, a)
                latest = max(latest, a)
            own_duration = (latest - earliest) + baseTime[i]
            return latest + own_duration

        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
        return dfs(0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.finishTime(3, [[0, 1], [1, 2]], [9, 5, 3]) == 17
        assert self.finishTime(3, [[0, 1], [0, 2]], [4, 7, 6]) == 12
        assert self.finishTime(4, [[0, 1], [0, 2], [2, 3]], [5, 8, 2, 1]) == 18
