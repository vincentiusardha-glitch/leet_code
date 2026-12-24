# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2397.Maximum%20Rows%20Covered%20by%20Columns
from functools import reduce
from operator import or_


class Solution:
    def maximumRows(self, matrix: list[list[int]], numSelect: int) -> int:
        rows = []
        for row in matrix:
            mask = reduce(or_, (1 << j for j, x in enumerate(row) if x), 0)
            rows.append(mask)

        ans = 0
        for mask in range(1 << len(matrix[0])):
            if mask.bit_count() != numSelect:
                continue
            t = sum((x & mask) == x for x in rows)
            ans = max(ans, t)
        return ans

    def run(self):
        # Time Complexity: O(2^nm)
        # Space Complexity: O(m)

        assert self.maximumRows([[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 0, 1]], 2) == 3
        assert self.maximumRows([[1], [0]], 1) == 2
