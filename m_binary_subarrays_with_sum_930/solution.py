# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0930.Binary%20Subarrays%20With%20Sum
from collections import Counter


class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        cnt = Counter({0: 1})
        ans = s = 0
        for v in nums:
            s += v
            ans += cnt[s - goal]
            cnt[s] += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.numSubarraysWithSum([1, 0, 1, 0, 1], 2) == 4
        assert self.numSubarraysWithSum([0, 0, 0, 0, 0], 0) == 15
