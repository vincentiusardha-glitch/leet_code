# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3933.Largest%20Local%20Values%20in%20a%20Matrix%20II
from collections import defaultdict


class Solution:
    def countLocalMaximums(self, matrix: list[list[int]]) -> int:
        m, n = len(matrix), len(matrix[0])
        rows = [0] * m
        groups = defaultdict(list)
        for i, row in enumerate(matrix):
            for j, x in enumerate(row):
                if x:
                    groups[x].append((i, j))

        count = 0
        for x in sorted(groups, reverse=True):
            # Each bit marks a cell strictly larger than the current value.
            for i, j in groups[x]:
                lo, hi = max(0, j - x), min(n, j + x + 1)
                mask = (1 << hi) - (1 << lo)
                inner = mask & ~(1 << (j + x))
                if j >= x:
                    inner &= ~(1 << (j - x))
                for r in range(max(0, i - x), min(m, i + x + 1)):
                    if rows[r] & (inner if abs(r - i) == x else mask):
                        break
                else:
                    count += 1
            for i, j in groups[x]:
                rows[i] |= 1 << j
        return count

    def run(self):
        # Time Complexity: O(m²·n)
        # Space Complexity: O(m·n)

        assert self.countLocalMaximums([[0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 2, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0]]) == 1
        assert self.countLocalMaximums([[1, 2], [3, 4]]) == 1
        assert self.countLocalMaximums([[1, 0, 1], [0, 1, 0], [1, 0, 1]]) == 5
        assert self.countLocalMaximums([[1, 1], [1, 1]]) == 4
