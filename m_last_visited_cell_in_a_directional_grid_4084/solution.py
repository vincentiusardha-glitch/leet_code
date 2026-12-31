# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4084.Last%20Visited%20Cell%20in%20a%20Directional%20Grid


class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        m, n = len(grid), len(grid[0])
        r = c = 0
        vis = [[False] * n for _ in range(m)]
        while 1:
            cur = [r, c]
            vis[r][c] = True
            match grid[r][c]:
                case "L":
                    c -= 1
                case "R":
                    c += 1
                case "U":
                    r -= 1
                case "D":
                    r += 1
            if 0 <= r < m and 0 <= c < n and not vis[r][c]:
                continue
            return cur

    def run(self):
        # Time Complexity: O(m·n)
        # Space Complexity: O(m·n)

        assert self.lastVisitedCell([['R', 'D'], ['U', 'L']]) == [1, 0]
        assert self.lastVisitedCell([['R', 'R', 'R']]) == [0, 2]
