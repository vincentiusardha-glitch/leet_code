# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2038.Remove%20Colored%20Pieces%20if%20Both%20Neighbors%20are%20the%20Same%20Color
from itertools import groupby


class Solution:
    def winnerOfGame(self, colors: str) -> bool:
        a = b = 0
        for c, v in groupby(colors):
            m = len(list(v)) - 2
            if m > 0 and c == 'A':
                a += m
            elif m > 0 and c == 'B':
                b += m
        return a > b

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.winnerOfGame('AAABABB') == True
        assert self.winnerOfGame('AA') == False
        assert self.winnerOfGame('ABBBBBBBAAA') == False
