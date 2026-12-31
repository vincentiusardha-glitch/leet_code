# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3332.Maximum%20Points%20Tourist%20Can%20Earn
from math import inf


class Solution:
    def maxScore(
        self, n: int, k: int, stayScore: list[list[int]], travelScore: list[list[int]]
    ) -> int:
        f = [[-inf] * n for _ in range(k + 1)]
        f[0] = [0] * n
        for i in range(1, k + 1):
            for j in range(n):
                for h in range(n):
                    f[i][j] = max(
                        f[i][j],
                        f[i - 1][h]
                        + (stayScore[i - 1][j] if j == h else travelScore[h][j]),
                    )
        return max(f[k])

    def run(self):
        # Time Complexity: O(k*n^2)
        # Space Complexity: O(k*n)

        assert self.maxScore(2, 1, [[2, 3]], [[0, 2], [1, 0]]) == 3
        assert self.maxScore(3, 2, [[3, 4, 2], [2, 1, 2]], [[0, 2, 1], [2, 0, 4], [3, 2, 0]]) == 8
