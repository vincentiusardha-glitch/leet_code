# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2679.Sum%20in%20a%20Matrix


class Solution:
    def matrixSum(self, nums: list[list[int]]) -> int:
        for row in nums:
            row.sort()
        return sum(map(max, zip(*nums)))

    def run(self):
        # Time Complexity: O(m*n*log(n))
        # Space Complexity: O(m+n)

        assert self.matrixSum([[7, 2, 1], [6, 4, 2], [6, 5, 3], [3, 2, 1]]) == 15
        assert self.matrixSum([[1]]) == 1
