# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1449.Form%20Largest%20Integer%20With%20Digits%20That%20Add%20up%20to%20Target
from math import inf


class Solution:
    def largestNumber(self, cost: list[int], target: int) -> str:
        f = [[-inf] * (target + 1) for _ in range(10)]
        f[0][0] = 0
        g = [[0] * (target + 1) for _ in range(10)]
        for i, c in enumerate(cost, 1):
            for j in range(target + 1):
                if j < c or f[i][j - c] + 1 < f[i - 1][j]:
                    f[i][j] = f[i - 1][j]
                    g[i][j] = j
                else:
                    f[i][j] = f[i][j - c] + 1
                    g[i][j] = j - c
        if f[9][target] < 0:
            return "0"
        ans = []
        i, j = 9, target
        while i:
            if j == g[i][j]:
                i -= 1
            else:
                ans.append(str(i))
                j = g[i][j]
        return "".join(ans)

    def run(self):
        # Time Complexity: O(t)
        # Space Complexity: O(t)

        assert self.largestNumber([4, 3, 2, 5, 6, 7, 2, 5, 5], 9) == "7772"
        assert self.largestNumber([7, 6, 5, 5, 5, 6, 8, 7, 8], 12) == "85"
        assert self.largestNumber([2, 4, 6, 2, 4, 6, 4, 4, 4], 5) == "0"
