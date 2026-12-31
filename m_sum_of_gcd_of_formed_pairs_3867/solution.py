# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3867.Sum%20of%20GCD%20of%20Formed%20Pairs
from math import gcd


class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        n = len(nums)
        prefix_gcd = [0] * n
        mx = 0
        for i, x in enumerate(nums):
            mx = max(mx, x)
            prefix_gcd[i] = gcd(x, mx)
        prefix_gcd.sort()
        return sum(gcd(prefix_gcd[i], prefix_gcd[-i - 1]) for i in range(n // 2))

    def run(self):
        # Time Complexity: O(n·(log(n)+log(maxVal)))
        # Space Complexity: O(n)

        assert self.gcdSum([2, 6, 4]) == 2
        assert self.gcdSum([3, 6, 2, 8]) == 5
