# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0799.Champagne%20Tower


class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        f = [[0] * 101 for _ in range(101)]
        f[0][0] = poured
        for i in range(query_row + 1):
            for j in range(i + 1):
                if f[i][j] > 1:
                    half = (f[i][j] - 1) / 2
                    f[i][j] = 1
                    f[i + 1][j] += half
                    f[i + 1][j + 1] += half
        return f[query_row][query_glass]

    def run(self):
        # Time Complexity: O(r^2)
        # Space Complexity: O(r^2)

        assert abs(self.champagneTower(1, 1, 1) - 0.0) < 1e-5
        assert abs(self.champagneTower(2, 1, 1) - 0.5) < 1e-5
        assert abs(self.champagneTower(100000009, 33, 17) - 1.0) < 1e-5
