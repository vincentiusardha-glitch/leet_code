# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3537.Fill%20a%20Special%20Grid


class Solution:
    def specialGrid(self, n: int) -> list[list[int]]:
        def dfs(x: int, y: int, k: int):
            if k == 1:
                nonlocal val
                ans[x][y] = val
                val += 1
                return

            dfs(x, y, k // 2)
            dfs(x + k // 2, y, k // 2)
            dfs(x + k // 2, y - k // 2, k // 2)
            dfs(x, y - k // 2, k // 2)

        m = 1 << n
        ans = [[0] * m for _ in range(m)]
        val = 0
        dfs(0, m - 1, m)
        return ans

    def run(self):
        # Time Complexity: O(4^n)
        # Space Complexity: O(4^n)

        assert self.specialGrid(0) == [[0]]
        assert self.specialGrid(1) == [[3, 0], [2, 1]]
        assert self.specialGrid(2) == [[15, 12, 3, 0], [14, 13, 2, 1], [11, 8, 7, 4], [10, 9, 6, 5]]
