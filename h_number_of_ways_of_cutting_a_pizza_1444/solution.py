# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1444.Number%20of%20Ways%20of%20Cutting%20a%20Pizza
from functools import cache


class Solution:
    def ways(self, pizza: list[str], k: int) -> int:
        @cache
        def dfs(i: int, j: int, k: int) -> int:
            if k == 0:
                return int(s[m][n] - s[i][n] - s[m][j] + s[i][j] > 0)
            ans = 0
            for x in range(i + 1, m):
                if s[x][n] - s[i][n] - s[x][j] + s[i][j] > 0:
                    ans += dfs(x, j, k - 1)
            for y in range(j + 1, n):
                if s[m][y] - s[i][y] - s[m][j] + s[i][j] > 0:
                    ans += dfs(i, y, k - 1)
            return ans % mod

        mod = 10**9 + 7
        m, n = len(pizza), len(pizza[0])
        s = [[0] * (n + 1) for _ in range(m + 1)]
        for i, row in enumerate(pizza, 1):
            for j, c in enumerate(row, 1):
                s[i][j] = s[i - 1][j] + s[i][j - 1] - s[i - 1][j - 1] + int(c == "A")
        return dfs(0, 0, k - 1)

    def run(self):
        # Time Complexity: O(k*m*n*(m+n))
        # Space Complexity: O(m*n*k)

        assert self.ways(["A..", "AAA", "..."], 3) == 3
        assert self.ways(["A..", "AA.", "..."], 3) == 1
        assert self.ways(["A..", "A..", "..."], 1) == 1
