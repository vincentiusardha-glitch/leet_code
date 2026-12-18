# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2247.Maximum%20Cost%20of%20Trip%20With%20K%20Highways
from math import inf
from collections import defaultdict


class Solution:
    def maximumCost(self, n: int, highways: list[list[int]], k: int) -> int:
        if k >= n:
            return -1
        g = defaultdict(list)
        for a, b, cost in highways:
            g[a].append((b, cost))
            g[b].append((a, cost))
        f = [[-inf] * n for _ in range(1 << n)]
        for i in range(n):
            f[1 << i][i] = 0
        ans = -1
        for i in range(1 << n):
            for j in range(n):
                if i >> j & 1:
                    for h, cost in g[j]:
                        if i >> h & 1:
                            f[i][j] = max(f[i][j], f[i ^ (1 << j)][h] + cost)
                if i.bit_count() == k + 1:
                    ans = max(ans, f[i][j])
        return ans

    def run(self):
        # Time Complexity: O(n^2*2^n)
        # Space Complexity: O(n*2^n)

        assert (
            self.maximumCost(
                5, [[0, 1, 4], [2, 1, 3], [1, 4, 11], [3, 2, 3], [3, 4, 2]], 3
            )
            == 17
        )
        assert self.maximumCost(4, [[0, 1, 3], [2, 3, 2]], 2) == -1
