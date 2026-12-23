# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1824.Minimum%20Sideway%20Jumps
from math import inf


class Solution:
    def minSideJumps(self, obstacles: list[int]) -> int:
        f = [1, 0, 1]
        for v in obstacles[1:]:
            for j in range(3):
                if v == j + 1:
                    f[j] = inf
                    break
            x = min(f) + 1
            for j in range(3):
                if v != j + 1:
                    f[j] = min(f[j], x)
        return min(f)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minSideJumps([0, 1, 2, 3, 0]) == 2
        assert self.minSideJumps([0, 1, 1, 3, 3, 0]) == 0
        assert self.minSideJumps([0, 2, 1, 0, 3, 0]) == 2
