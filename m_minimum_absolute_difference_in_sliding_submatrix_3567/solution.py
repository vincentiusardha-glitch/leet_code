# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3567.Minimum%20Absolute%20Difference%20in%20Sliding%20Submatrix
from itertools import pairwise


class Solution:
    def minAbsDiff(self, grid: list[list[int]], k: int) -> list[list[int]]:
        m, n = len(grid), len(grid[0])
        ans = [[0] * (n - k + 1) for _ in range(m - k + 1)]
        for i in range(m - k + 1):
            for j in range(n - k + 1):
                nums = []
                for x in range(i, i + k):
                    for y in range(j, j + k):
                        nums.append(grid[x][y])
                nums.sort()
                d = min((abs(a - b) for a, b in pairwise(nums) if a != b), default=0)
                ans[i][j] = d
        return ans

    def run(self):
        # Time Complexity: O((m-k+1)(n-k+1)k^2log(k))
        # Space Complexity: O(k^2)

        assert self.minAbsDiff([[1, 8], [3, -2]], 2) == [[2]]
        assert self.minAbsDiff([[3, -1]], 1) == [[0, 0]]
        assert self.minAbsDiff([[1, -2, 3], [2, 3, 5]], 2) == [[1, 2]]
