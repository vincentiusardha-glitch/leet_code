# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3529.Count%20Cells%20in%20Overlapping%20Horizontal%20and%20Vertical%20Substrings
from itertools import accumulate


class Solution:
    def countCells(self, grid: list[list[str]], pattern: str) -> int:
        size = len(pattern)
        prefix = [0] * size
        matched = 0
        for i in range(1, size):
            while matched and pattern[i] != pattern[matched]:
                matched = prefix[matched - 1]
            if pattern[i] == pattern[matched]:
                matched += 1
            prefix[i] = matched

        def covered(text: str) -> list[int]:
            delta = [0] * (len(text) + 1)
            matched = 0
            for end, char in enumerate(text, 1):
                while matched and char != pattern[matched]:
                    matched = prefix[matched - 1]
                if char == pattern[matched]:
                    matched += 1
                if matched == size:
                    delta[end - size] += 1
                    delta[end] -= 1
                    matched = prefix[-1]
            return list(accumulate(delta))

        m, n = len(grid), len(grid[0])
        rows = covered("".join(map("".join, grid)))
        cols = covered("".join(map("".join, zip(*grid))))
        return sum(rows[i * n + j] > 0 and cols[j * m + i] > 0 for i in range(m) for j in range(n))

    def run(self):
        # Time Complexity: O(m*n+L)
        # Space Complexity: O(m*n+L)

        assert self.countCells([['a', 'a', 'c', 'c'], ['b', 'b', 'b', 'c'], ['a', 'a', 'b', 'a'], ['c', 'a', 'a', 'c'], ['a', 'a', 'b', 'a']], 'abaca') == 1
        assert self.countCells([['c', 'a', 'a', 'a'], ['a', 'a', 'b', 'a'], ['b', 'b', 'a', 'a'], ['a', 'a', 'b', 'a']], 'aba') == 4
        assert self.countCells([['a']], 'a') == 1
        assert self.countCells([["g"] * 500 for _ in range(200)], "g" * 50000) == 100000
