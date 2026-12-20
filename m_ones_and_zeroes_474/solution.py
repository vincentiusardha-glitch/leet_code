# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0474.Ones%20and%20Zeroes


class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        sz = len(strs)
        f = [[[0] * (n + 1) for _ in range(m + 1)] for _ in range(sz + 1)]
        for i, s in enumerate(strs, 1):
            a, b = s.count("0"), s.count("1")
            for j in range(m + 1):
                for k in range(n + 1):
                    f[i][j][k] = f[i - 1][j][k]
                    if j >= a and k >= b:
                        f[i][j][k] = max(f[i][j][k], f[i - 1][j - a][k - b] + 1)
        return f[sz][m][n]

    def run(self):
        # Time Complexity: O(L*m*n)
        # Space Complexity: O(L*m*n)

        assert self.findMaxForm(['10', '0001', '111001', '1', '0'], 5, 3) == 4
        assert self.findMaxForm(['10', '0', '1'], 1, 1) == 2
