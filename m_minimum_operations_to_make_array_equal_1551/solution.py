# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1551.Minimum%20Operations%20to%20Make%20Array%20Equal


class Solution:
    def minOperations(self, n: int) -> int:
        return sum(n - (i << 1 | 1) for i in range(n >> 1))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minOperations(3) == 2
        assert self.minOperations(6) == 9
