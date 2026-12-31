# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3899.Angles%20of%20a%20Triangle
from math import acos, degrees


class Solution:
    def internalAngles(self, sides: list[int]) -> list[float]:
        sides.sort()
        a, b, c = sides
        if a + b <= c:
            return []
        A = degrees(acos((b**2 + c**2 - a**2) / (2 * b * c)))
        B = degrees(acos((a**2 + c**2 - b**2) / (2 * a * c)))
        C = 180 - A - B
        return [A, B, C]

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert [round(x, 4) for x in self.internalAngles([3, 4, 5])] == [36.8699, 53.1301, 90.0]
        assert self.internalAngles([2, 4, 2]) == []
