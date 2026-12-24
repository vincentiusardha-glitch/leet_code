# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2831.Find%20the%20Longest%20Equal%20Subarray
from collections import Counter


class Solution:
    def longestEqualSubarray(self, nums: list[int], k: int) -> int:
        cnt = Counter()
        l = 0
        mx = 0
        for r, x in enumerate(nums):
            cnt[x] += 1
            mx = max(mx, cnt[x])
            if r - l + 1 - mx > k:
                cnt[nums[l]] -= 1
                l += 1
        return mx

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.longestEqualSubarray([1, 3, 2, 3, 1, 3], 3) == 3
        assert self.longestEqualSubarray([1, 1, 2, 2, 1, 1], 2) == 4
