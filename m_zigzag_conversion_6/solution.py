# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0006.Zigzag%20Conversion
from itertools import chain


class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        g = [[] for _ in range(numRows)]
        i, k = 0, -1
        for c in s:
            g[i].append(c)
            if i == 0 or i == numRows - 1:
                k = -k
            i += k
        return ''.join(chain(*g))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.convert('PAYPALISHIRING', 3) == 'PAHNAPLSIIGYIR'
        assert self.convert('PAYPALISHIRING', 4) == 'PINALSIGYAHRPI'
        assert self.convert('A', 1) == 'A'
