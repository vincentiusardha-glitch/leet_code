# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2732.Find%20a%20Good%20Subset%20of%20the%20Matrix


class Solution:
    def goodSubsetofBinaryMatrix(self, grid: list[list[int]]) -> list[int]:
        g = {}
        for i, row in enumerate(grid):
            mask = 0
            for j, x in enumerate(row):
                mask |= x << j
            if mask == 0:
                return [i]
            g[mask] = i
        for a, i in g.items():
            for b, j in g.items():
                if (a & b) == 0:
                    return sorted([i, j])
        return []

    def run(self):
        # Time Complexity: O(n*2^m)
        # Space Complexity: O(2^m)

        assert self.goodSubsetofBinaryMatrix(
            [[0, 1, 1, 0], [0, 0, 0, 1], [1, 1, 1, 1]]
        ) == [0, 1]
        assert self.goodSubsetofBinaryMatrix([[0]]) == [0]
        assert self.goodSubsetofBinaryMatrix([[1, 1, 1], [1, 1, 1]]) == []
