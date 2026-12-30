# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3746.Minimum%20String%20Length%20After%20Balanced%20Removals


class Solution:
    def minLengthAfterRemovals(self, s: str) -> int:
        a = s.count("a")
        b = len(s) - a
        return abs(a - b)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minLengthAfterRemovals('aabbab') == 0
        assert self.minLengthAfterRemovals('aaaa') == 4
        assert self.minLengthAfterRemovals('aaabb') == 1
