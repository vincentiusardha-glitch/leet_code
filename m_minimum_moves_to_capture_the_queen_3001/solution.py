# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3001.Minimum%20Moves%20to%20Capture%20The%20Queen


class Solution:
    def minMovesToCaptureTheQueen(
        self, a: int, b: int, c: int, d: int, e: int, f: int
    ) -> int:
        if a == e and (c != a or (d - b) * (d - f) > 0):
            return 1
        if b == f and (d != b or (c - a) * (c - e) > 0):
            return 1
        if c - e == d - f and (a - e != b - f or (a - c) * (a - e) > 0):
            return 1
        if c - e == f - d and (a - e != f - b or (a - c) * (a - e) > 0):
            return 1
        return 2

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.minMovesToCaptureTheQueen(1, 1, 8, 8, 2, 3) == 2
        assert self.minMovesToCaptureTheQueen(5, 3, 3, 4, 5, 2) == 1
