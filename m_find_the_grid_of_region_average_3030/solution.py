# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3030.Find%20the%20Grid%20of%20Region%20Average


class Solution:
    def resultGrid(self, image: list[list[int]], threshold: int) -> list[list[int]]:
        n, m = len(image), len(image[0])
        ans = [[0] * m for _ in range(n)]
        ct = [[0] * m for _ in range(n)]
        for i in range(n - 2):
            for j in range(m - 2):
                region = True
                for k in range(3):
                    for l in range(2):
                        region &= (
                            abs(image[i + k][j + l] - image[i + k][j + l + 1])
                            <= threshold
                        )
                for k in range(2):
                    for l in range(3):
                        region &= (
                            abs(image[i + k][j + l] - image[i + k + 1][j + l])
                            <= threshold
                        )

                if region:
                    tot = 0
                    for k in range(3):
                        for l in range(3):
                            tot += image[i + k][j + l]
                    for k in range(3):
                        for l in range(3):
                            ct[i + k][j + l] += 1
                            ans[i + k][j + l] += tot // 9

        for i in range(n):
            for j in range(m):
                if ct[i][j] == 0:
                    ans[i][j] = image[i][j]
                else:
                    ans[i][j] //= ct[i][j]

        return ans

    def run(self):
        # Time Complexity: O(m*n)
        # Space Complexity: O(m*n)

        assert self.resultGrid([[5, 6, 7, 10], [8, 9, 10, 10], [11, 12, 13, 10]], 3) == [[9, 9, 9, 9], [9, 9, 9, 9], [9, 9, 9, 9]]
        assert self.resultGrid([[10, 20, 30], [15, 25, 35], [20, 30, 40], [25, 35, 45]], 12) == [[25, 25, 25], [27, 27, 27], [27, 27, 27], [30, 30, 30]]
        assert self.resultGrid([[5, 6, 7], [8, 9, 10], [11, 12, 13]], 1) == [[5, 6, 7], [8, 9, 10], [11, 12, 13]]
