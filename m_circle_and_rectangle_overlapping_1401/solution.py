# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1401.Circle%20and%20Rectangle%20Overlapping


class Solution:
    def checkOverlap(
        self,
        radius: int,
        xCenter: int,
        yCenter: int,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
    ) -> bool:
        def f(i: int, j: int, k: int) -> int:
            if i <= k <= j:
                return 0
            return i - k if k < i else k - j

        a = f(x1, x2, xCenter)
        b = f(y1, y2, yCenter)
        return a * a + b * b <= radius * radius

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.checkOverlap(1, 0, 0, 1, -1, 3, 1) == True
        assert self.checkOverlap(1, 1, 1, 1, -3, 2, -1) == False
        assert self.checkOverlap(1, 0, 0, -1, 0, 0, 1) == True
