# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1992.Find%20All%20Groups%20of%20Farmland


class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []
        for i in range(m):
            j = 0
            while j < n:
                if land[i][j] == 0:
                    j += 1
                    continue
                y = j
                while y + 1 < n and land[i][y + 1] == 1:
                    y += 1
                if i == 0 or land[i - 1][j] == 0:
                    x = i
                    while x + 1 < m and land[x + 1][j] == 1:
                        x += 1
                    ans.append([i, j, x, y])
                j = y + 1
        return ans

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(1)

        assert self.findFarmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]) == [[0, 0, 0, 0], [1, 1, 2, 2]]
        assert self.findFarmland([[1, 1], [1, 1]]) == [[0, 0, 1, 1]]
        assert self.findFarmland([[0]]) == []
