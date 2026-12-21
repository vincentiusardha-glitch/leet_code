# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1386.Cinema%20Seat%20Allocation
from collections import defaultdict


class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: list[list[int]]) -> int:
        d = defaultdict(int)
        for i, j in reservedSeats:
            d[i] |= 1 << (10 - j)
        masks = (0b0111100000, 0b0000011110, 0b0001111000)
        ans = (n - len(d)) * 2
        for x in d.values():
            for mask in masks:
                if (x & mask) == 0:
                    x |= mask
                    ans += 1
        return ans

    def run(self):
        # Time Complexity: O(m)
        # Space Complexity: O(m)

        assert self.maxNumberOfFamilies(3, [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]]) == 4
        assert self.maxNumberOfFamilies(2, [[2, 1], [1, 8], [2, 6]]) == 2
        assert self.maxNumberOfFamilies(4, [[4, 3], [1, 4], [4, 6], [1, 7]]) == 4
