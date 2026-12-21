# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1033.Moving%20Stones%20Until%20Consecutive


class Solution:
    def numMovesStones(self, a: int, b: int, c: int) -> list[int]:
        x, z = min(a, b, c), max(a, b, c)
        y = a + b + c - x - z
        mi = mx = 0
        if z - x > 2:
            mi = 1 if y - x < 3 or z - y < 3 else 2
            mx = z - x - 2
        return [mi, mx]

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.numMovesStones(1, 2, 5) == [1, 2]
        assert self.numMovesStones(4, 3, 2) == [0, 0]
        assert self.numMovesStones(3, 5, 1) == [1, 2]
