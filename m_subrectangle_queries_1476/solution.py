# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1476.Subrectangle%20Queries


class SubrectangleQueries:
    def __init__(self, rectangle: list[list[int]]):
        self.g = rectangle
        self.ops = []

    def updateSubrectangle(
        self, row1: int, col1: int, row2: int, col2: int, newValue: int
    ) -> None:
        self.ops.append((row1, col1, row2, col2, newValue))

    def getValue(self, row: int, col: int) -> int:
        for r1, c1, r2, c2, v in self.ops[::-1]:
            if r1 <= row <= r2 and c1 <= col <= c2:
                return v
        return self.g[row][col]


class Solution:

    def run(self):
        # Time Complexity: O(1) per update, O(q) per lookup after q updates)
        # Space Complexity: O(q)

        obj = SubrectangleQueries([[1, 2, 1], [4, 3, 4], [3, 2, 1], [1, 1, 1]])
        assert obj.getValue(0, 2) == 1
        obj.updateSubrectangle(0, 0, 3, 2, 5)
        assert obj.getValue(0, 2) == 5
        assert obj.getValue(3, 1) == 5
        obj.updateSubrectangle(3, 0, 3, 2, 10)
        assert obj.getValue(3, 1) == 10
        assert obj.getValue(0, 2) == 5
