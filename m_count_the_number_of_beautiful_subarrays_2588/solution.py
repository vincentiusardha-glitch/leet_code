# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2588.Count%20the%20Number%20of%20Beautiful%20Subarrays
from collections import Counter


class Solution:
    def beautifulSubarrays(self, nums: list[int]) -> int:
        cnt = Counter({0: 1})
        ans = mask = 0
        for x in nums:
            mask ^= x
            ans += cnt[mask]
            cnt[mask] += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.beautifulSubarrays([4, 3, 1, 2, 4]) == 2
        assert self.beautifulSubarrays([1, 10, 4]) == 0
