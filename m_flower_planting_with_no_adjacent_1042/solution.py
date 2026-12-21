# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1042.Flower%20Planting%20With%20No%20Adjacent
from collections import defaultdict


class Solution:
    def gardenNoAdj(self, n: int, paths: list[list[int]]) -> list[int]:
        g = defaultdict(list)
        for x, y in paths:
            x, y = x - 1, y - 1
            g[x].append(y)
            g[y].append(x)
        ans = [0] * n
        for x in range(n):
            used = {ans[y] for y in g[x]}
            for c in range(1, 5):
                if c not in used:
                    ans[x] = c
                    break
        return ans

    def run(self):
        # Time Complexity: O(V+E)
        # Space Complexity: O(V+E)

        edges = [[1,2],[2,3],[3,1]]
        colors = self.gardenNoAdj(3, edges)
        assert len(colors) == 3 and all(1 <= c <= 4 for c in colors)
        assert all(colors[i-1] != colors[j-1] for i,j in edges)
