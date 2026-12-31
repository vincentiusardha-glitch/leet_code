# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3993.Maximum%20Value%20of%20an%20Alternating%20Sequence


class Solution:
    def maximumValue(self, n: int, s: int, m: int) -> int:
        if n == 1:
            return s
        return s + n // 2 * (m - 1) + 1

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.maximumValue(4, 3, 5) == 12
        assert self.maximumValue(2, 4, 3) == 7
