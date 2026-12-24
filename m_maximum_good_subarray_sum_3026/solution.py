# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3026.Maximum%20Good%20Subarray%20Sum
from math import inf


class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        ans = -inf
        p = {nums[0]: 0}
        s, n = 0, len(nums)
        for i, x in enumerate(nums):
            s += x
            if x - k in p:
                ans = max(ans, s - p[x - k])
            if x + k in p:
                ans = max(ans, s - p[x + k])
            if i + 1 < n and (nums[i + 1] not in p or p[nums[i + 1]] > s):
                p[nums[i + 1]] = s
        return 0 if ans == -inf else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumSubarraySum([1, 2, 3, 4, 5, 6], 1) == 11
        assert self.maximumSubarraySum([-1, 3, 2, 4, 5], 3) == 11
        assert self.maximumSubarraySum([-1, -2, -3, -4], 2) == -6
