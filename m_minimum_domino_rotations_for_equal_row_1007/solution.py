# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1007.Minimum%20Domino%20Rotations%20For%20Equal%20Row
from math import inf


class Solution:
    def minDominoRotations(self, tops: list[int], bottoms: list[int]) -> int:
        def f(x: int) -> int:
            cnt1 = cnt2 = 0
            for a, b in zip(tops, bottoms):
                if x not in (a, b):
                    return inf
                cnt1 += a == x
                cnt2 += b == x
            return len(tops) - max(cnt1, cnt2)

        ans = min(f(tops[0]), f(bottoms[0]))
        return -1 if ans == inf else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minDominoRotations([2, 1, 2, 4, 2, 2], [5, 2, 6, 2, 3, 2]) == 2
        assert self.minDominoRotations([3, 5, 1, 2, 3], [3, 6, 3, 3, 4]) == -1
