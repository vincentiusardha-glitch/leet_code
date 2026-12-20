# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0319.Bulb%20Switcher
from math import sqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(sqrt(n))

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.bulbSwitch(3) == 1
        assert self.bulbSwitch(0) == 0
        assert self.bulbSwitch(1) == 1
