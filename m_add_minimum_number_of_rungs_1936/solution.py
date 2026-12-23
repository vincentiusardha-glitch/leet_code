# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1936.Add%20Minimum%20Number%20of%20Rungs
from itertools import pairwise


class Solution:
    def addRungs(self, rungs: list[int], dist: int) -> int:
        rungs = [0] + rungs
        return sum((b - a - 1) // dist for a, b in pairwise(rungs))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.addRungs([1, 3, 5, 10], 2) == 2
        assert self.addRungs([3, 6, 8, 10], 3) == 0
        assert self.addRungs([3, 4, 6, 7], 2) == 1
