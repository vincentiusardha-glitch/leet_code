# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1611.Minimum%20One%20Bit%20Operations%20to%20Make%20Integers%20Zero


class Solution:
    def minimumOneBitOperations(self, n: int) -> int:
        ans = 0
        while n:
            ans ^= n
            n >>= 1
        return ans

    def run(self):
        # Time Complexity: O(log V)
        # Space Complexity: O(log V)

        assert self.minimumOneBitOperations(3) == 2
        assert self.minimumOneBitOperations(6) == 4
