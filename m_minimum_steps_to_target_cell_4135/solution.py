# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4135.Minimum%20Steps%20to%20Target%20Cell


class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        dirs = (-1, 0, 1, 0, -1)
        m, n = len(grid), len(grid[0])
        q = []
        vis = [[False] * n for _ in range(m)]
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                a = i == 0 and (x >> 0 & 1) == 1
                b = i == m - 1 and (x >> 2 & 1) == 1
                c = j == 0 and (x >> 3 & 1) == 1
                d = j == n - 1 and (x >> 1 & 1) == 1
                if a or b or c or d:
                    vis[i][j] = True
                    q.append((i, j))
        ans = 1
        while q:
            nq = []
            for i, j in q:
                if i == target[0] and j == target[1]:
                    return ans
                for k in range(4):
                    if grid[i][j] >> k & 1:
                        x, y = i + dirs[k], j + dirs[k + 1]
                        if 0 <= x < m and 0 <= y < n and not vis[x][y]:
                            vis[x][y] = True
                            nq.append((x, y))
            q = nq
            ans += 1
        return -1

    def run(self):
        # Time Complexity: O(m·n)
        # Space Complexity: O(m·n)

        assert self.minStepsToTarget([[3, 12, 0], [0, 3, 8]], [1, 2]) == 4
        assert self.minStepsToTarget([[6, 12], [3, 9]], [1, 1]) == -1
        assert self.minStepsToTarget([[1]], [0, 0]) == 1
