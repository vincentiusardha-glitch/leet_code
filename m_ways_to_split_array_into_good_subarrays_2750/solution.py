# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2750.Ways%20to%20Split%20Array%20Into%20Good%20Subarrays


class Solution:
    def numberOfGoodSubarraySplits(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        ans, j = 1, -1
        for i, x in enumerate(nums):
            if x == 0:
                continue
            if j > -1:
                ans = ans * (i - j) % mod
            j = i
        return 0 if j == -1 else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.numberOfGoodSubarraySplits([0, 1, 0, 0, 1]) == 3
        assert self.numberOfGoodSubarraySplits([0, 1, 0]) == 1
