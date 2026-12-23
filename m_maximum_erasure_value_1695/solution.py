# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1695.Maximum%20Erasure%20Value
from itertools import accumulate


class Solution:
    def maximumUniqueSubarray(self, nums: list[int]) -> int:
        d = [0] * (max(nums) + 1)
        s = list(accumulate(nums, initial=0))
        ans = j = 0
        for i, v in enumerate(nums, 1):
            j = max(j, d[v])
            ans = max(ans, s[i] - s[j])
            d[v] = i
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumUniqueSubarray([4, 2, 4, 5, 6]) == 17
        assert self.maximumUniqueSubarray([5, 2, 1, 2, 5, 2, 1, 2, 5]) == 8
