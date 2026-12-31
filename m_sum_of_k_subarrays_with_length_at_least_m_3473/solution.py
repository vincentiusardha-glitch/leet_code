# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3473.Sum%20of%20K%20Subarrays%20With%20Length%20at%20Least%20M
from math import inf
from itertools import accumulate


class Solution:
    def maxSum(self, nums: list[int], k: int, m: int) -> int:
        prefix = list(accumulate(nums, initial=0))
        dp = [0] * len(prefix)
        for _ in range(k):
            nxt = [-inf] * len(dp)
            best = -inf
            for i in range(m, len(dp)):
                best = max(best, dp[i - m] - prefix[i - m])
                nxt[i] = max(nxt[i - 1], prefix[i] + best)
            dp = nxt
        return dp[-1]

    def run(self):
        # Time Complexity: O(n*k)
        # Space Complexity: O(n)

        assert self.maxSum([1, 2, -1, 3, 3, 4], 2, 2) == 13
        assert self.maxSum([-10, 3, -1, -2], 4, 1) == -10
