# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1901.Find%20a%20Peak%20Element%20II


class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        l, r = 0, len(mat) - 1
        while l < r:
            mid = (l + r) >> 1
            j = mat[mid].index(max(mat[mid]))
            if mat[mid][j] > mat[mid + 1][j]:
                r = mid
            else:
                l = mid + 1
        return [l, mat[l].index(max(mat[l]))]

    def run(self):
        # Time Complexity: O(n*log(m))
        # Space Complexity: O(1)

        assert self.findPeakGrid([[1, 4], [3, 2]]) == [0, 1]
        assert self.findPeakGrid([[10, 20, 15], [21, 30, 14], [7, 16, 32]]) == [1, 1]
