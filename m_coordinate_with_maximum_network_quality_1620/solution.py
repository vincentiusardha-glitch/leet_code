# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1620.Coordinate%20With%20Maximum%20Network%20Quality
from math import floor


class Solution:
    def bestCoordinate(self, towers: list[list[int]], radius: int) -> list[int]:
        mx = 0
        ans = [0, 0]
        for i in range(51):
            for j in range(51):
                t = 0
                for x, y, q in towers:
                    d = ((x - i) ** 2 + (y - j) ** 2) ** 0.5
                    if d <= radius:
                        t += floor(q / (1 + d))
                if t > mx:
                    mx = t
                    ans = [i, j]
        return ans

    def run(self):
        # Time Complexity: O(r^2*n)
        # Space Complexity: O(1)

        assert self.bestCoordinate([[1, 2, 5], [2, 1, 7], [3, 1, 9]], 2) == [2, 1]
        assert self.bestCoordinate([[23, 11, 21]], 9) == [23, 11]
        assert self.bestCoordinate([[1, 2, 13], [2, 1, 7], [0, 1, 9]], 2) == [1, 2]
