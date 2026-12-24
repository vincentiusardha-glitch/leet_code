# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2579.Count%20Total%20Number%20of%20Colored%20Cells


class Solution:
    def coloredCells(self, n: int) -> int:
        return 2 * n * (n - 1) + 1

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.coloredCells(1) == 1
        assert self.coloredCells(2) == 5
