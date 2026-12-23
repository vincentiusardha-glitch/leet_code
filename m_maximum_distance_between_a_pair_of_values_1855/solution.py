# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1855.Maximum%20Distance%20Between%20a%20Pair%20of%20Values
from bisect import bisect_left


class Solution:
    def maxDistance(self, nums1: list[int], nums2: list[int]) -> int:
        ans = 0
        nums2 = nums2[::-1]
        for i, v in enumerate(nums1):
            j = len(nums2) - bisect_left(nums2, v) - 1
            ans = max(ans, j - i)
        return ans

    def run(self):
        # Time Complexity: O(mlog(n))
        # Space Complexity: O(1)

        assert self.maxDistance([55, 30, 5, 4, 2], [100, 20, 10, 10, 5]) == 2
        assert self.maxDistance([2, 2, 2], [10, 10, 1]) == 1
        assert self.maxDistance([30, 29, 19, 5], [25, 25, 25, 25, 25]) == 2
