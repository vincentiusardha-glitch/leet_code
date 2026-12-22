# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1039.Minimum%20Score%20Triangulation%20of%20Polygon
from functools import cache


class Solution:
    def minScoreTriangulation(self, values: list[int]) -> int:
        @cache
        def dfs(i: int, j: int) -> int:
            if i + 1 == j:
                return 0
            return min(
                dfs(i, k) + dfs(k, j) + values[i] * values[k] * values[j]
                for k in range(i + 1, j)
            )

        return dfs(0, len(values) - 1)

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^2)

        assert self.minScoreTriangulation([1, 2, 3]) == 6
        assert self.minScoreTriangulation([3, 7, 4, 5]) == 144
        assert self.minScoreTriangulation([1, 3, 1, 4, 1, 5]) == 13
