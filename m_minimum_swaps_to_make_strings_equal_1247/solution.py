# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1247.Minimum%20Swaps%20to%20Make%20Strings%20Equal


class Solution:
    def minimumSwap(self, s1: str, s2: str) -> int:
        xy = yx = 0
        for a, b in zip(s1, s2):
            xy += a < b
            yx += a > b
        if (xy + yx) % 2:
            return -1
        return xy // 2 + yx // 2 + xy % 2 + yx % 2

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumSwap('xx', 'yy') == 1
        assert self.minimumSwap('xy', 'yx') == 2
        assert self.minimumSwap('xx', 'xy') == -1
