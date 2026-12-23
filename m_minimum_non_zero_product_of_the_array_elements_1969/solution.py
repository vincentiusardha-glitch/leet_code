# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1969.Minimum%20Non-Zero%20Product%20of%20the%20Array%20Elements


class Solution:
    def minNonZeroProduct(self, p: int) -> int:
        mod = 10**9 + 7
        return (2**p - 1) * pow(2**p - 2, 2 ** (p - 1) - 1, mod) % mod

    def run(self):
        # Time Complexity: O(p)
        # Space Complexity: O(1)

        assert self.minNonZeroProduct(1) == 1
        assert self.minNonZeroProduct(2) == 6
        assert self.minNonZeroProduct(3) == 1512
