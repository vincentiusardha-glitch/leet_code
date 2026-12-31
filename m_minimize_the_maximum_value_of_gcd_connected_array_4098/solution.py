# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4098.Minimize%20the%20Maximum%20Value%20of%20GCD-Connected%20Array
from math import isqrt


class Solution:
    def minimumMaxValue(self, n: int, index: int, value: int) -> int:
        if value == 1:
            return -1
        p = value
        for x in range(2, isqrt(value) + 1):
            if value % x == 0:
                p = x
                break
        if value - p - (index - 1) * 2 <= 0:
            return -1
        if index == n - 1:
            return value
        return value + p + (n - 2 - index) * 2

    def run(self):
        # Time Complexity: O(sqrt(value))
        # Space Complexity: O(1)

        assert self.minimumMaxValue(4, 2, 8) == 10
        assert self.minimumMaxValue(2, 1, 3) == -1
        assert self.minimumMaxValue(2, 0, 3) == 6
