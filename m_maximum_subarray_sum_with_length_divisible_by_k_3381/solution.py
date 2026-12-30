# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3381.Maximum%20Subarray%20Sum%20With%20Length%20Divisible%20by%20K
from math import inf


class Solution:
    def maxSubarraySum(self, nums: list[int], k: int) -> int:
        f = [inf] * k
        ans = -inf
        s = f[-1] = 0
        for i, x in enumerate(nums):
            s += x
            ans = max(ans, s - f[i % k])
            f[i % k] = min(f[i % k], s)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(k)

        assert self.maxSubarraySum([1, 2], 1) == 3
        assert self.maxSubarraySum([-1, -2, -3, -4, -5], 4) == -10
        assert self.maxSubarraySum([-5, 1, 2, -3, 4], 2) == 4
