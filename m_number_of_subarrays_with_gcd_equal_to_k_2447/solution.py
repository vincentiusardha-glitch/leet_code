# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2447.Number%20of%20Subarrays%20With%20GCD%20Equal%20to%20K
from math import gcd


class Solution:
    def subarrayGCD(self, nums: list[int], k: int) -> int:
        ans = 0
        for i in range(len(nums)):
            g = 0
            for x in nums[i:]:
                g = gcd(g, x)
                ans += g == k
        return ans

    def run(self):
        # Time Complexity: O(n^2*log(M))
        # Space Complexity: O(1)

        assert self.subarrayGCD([9, 3, 1, 2, 6, 3], 3) == 4
        assert self.subarrayGCD([4], 7) == 0
