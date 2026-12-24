# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2834.Find%20the%20Minimum%20Possible%20Sum%20of%20a%20Beautiful%20Array


class Solution:
    def minimumPossibleSum(self, n: int, target: int) -> int:
        mod = 10**9 + 7
        m = target // 2
        if n <= m:
            return ((1 + n) * n // 2) % mod
        return ((1 + m) * m // 2 + (target + target + n - m - 1) * (n - m) // 2) % mod

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.minimumPossibleSum(2, 3) == 4
        assert self.minimumPossibleSum(3, 3) == 8
        assert self.minimumPossibleSum(1, 1) == 1
