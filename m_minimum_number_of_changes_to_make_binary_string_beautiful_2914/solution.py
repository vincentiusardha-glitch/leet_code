# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2914.Minimum%20Number%20of%20Changes%20to%20Make%20Binary%20String%20Beautiful


class Solution:
    def minChanges(self, s: str) -> int:
        return sum(s[i] != s[i - 1] for i in range(1, len(s), 2))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minChanges('1001') == 2
        assert self.minChanges('10') == 1
        assert self.minChanges('0000') == 0
