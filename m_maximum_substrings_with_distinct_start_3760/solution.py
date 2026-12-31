# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3760.Maximum%20Substrings%20With%20Distinct%20Start


class Solution:
    def maxDistinct(self, s: str) -> int:
        return len(set(s))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxDistinct('abab') == 2
        assert self.maxDistinct('abcd') == 4
        assert self.maxDistinct('aaaa') == 1
