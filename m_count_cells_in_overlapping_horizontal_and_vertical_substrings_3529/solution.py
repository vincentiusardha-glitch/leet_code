# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3529.Count%20Cells%20in%20Overlapping%20Horizontal%20and%20Vertical%20Substrings
from itertools import accumulate


import re

class Solution:
    def countCells(self, grid: list[list[str]], pattern: str) -> int:
        def covered(text: str) -> list[int]:
            delta = [0] * (len(text) + 1)
            for match in re.finditer("(?=" + re.escape(pattern) + ")", text):
                delta[match.start()] += 1
                delta[match.start() + len(pattern)] -= 1
            return list(accumulate(delta))

        m, n = len(grid), len(grid[0])
        rows = covered("".join(map("".join, grid)))
        cols = covered("".join(map("".join, zip(*grid))))
        return sum(rows[i * n + j] > 0 and cols[j * m + i] > 0 for i in range(m) for j in range(n))

    def run(self):
        # Time Complexity: O(m*n*L)
        # Space Complexity: O(m*n+L)

        assert self.countCells([['a', 'a', 'c', 'c'], ['b', 'b', 'b', 'c'], ['a', 'a', 'b', 'a'], ['c', 'a', 'a', 'c'], ['a', 'a', 'b', 'a']], 'abaca') == 1
        assert self.countCells([['c', 'a', 'a', 'a'], ['a', 'a', 'b', 'a'], ['b', 'b', 'a', 'a'], ['a', 'a', 'b', 'a']], 'aba') == 4
        assert self.countCells([['a']], 'a') == 1
