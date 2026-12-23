# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1680.Concatenation%20of%20Consecutive%20Binary%20Numbers


class Solution:
    def concatenatedBinary(self, n: int) -> int:
        mod = 10**9 + 7
        ans = 0
        for i in range(1, n + 1):
            ans = (ans << i.bit_length() | i) % mod
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.concatenatedBinary(1) == 1
        assert self.concatenatedBinary(3) == 27
        assert self.concatenatedBinary(12) == 505379714
