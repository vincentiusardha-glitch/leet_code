# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0172.Factorial%20Trailing%20Zeroes


class Solution:
    def trailingZeroes(self, n: int) -> int:
        ans = 0
        while n:
            n //= 5
            ans += n
        return ans

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.trailingZeroes(3) == 0
        assert self.trailingZeroes(5) == 1
        assert self.trailingZeroes(0) == 0
