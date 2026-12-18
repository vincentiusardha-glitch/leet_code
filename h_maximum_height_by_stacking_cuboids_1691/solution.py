# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1691.Maximum%20Height%20by%20Stacking%20Cuboids


class Solution:
    def maxHeight(self, cuboids: list[list[int]]) -> int:
        for c in cuboids:
            c.sort()
        cuboids.sort()
        n = len(cuboids)
        f = [0] * n
        for i in range(n):
            for j in range(i):
                if cuboids[j][1] <= cuboids[i][1] and cuboids[j][2] <= cuboids[i][2]:
                    f[i] = max(f[i], f[j])
            f[i] += cuboids[i][2]
        return max(f)

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.maxHeight([[50, 45, 20], [95, 37, 53], [45, 23, 12]]) == 190
        assert self.maxHeight([[38, 25, 45], [76, 35, 3]]) == 76
        assert (
            self.maxHeight(
                [
                    [7, 11, 17],
                    [7, 17, 11],
                    [11, 7, 17],
                    [11, 17, 7],
                    [17, 7, 11],
                    [17, 11, 7],
                ]
            )
            == 102
        )
