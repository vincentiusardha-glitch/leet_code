# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2918.Minimum%20Equal%20Sum%20of%20Two%20Arrays%20After%20Replacing%20Zeros


class Solution:
    def minSum(self, nums1: list[int], nums2: list[int]) -> int:
        s1 = sum(nums1) + nums1.count(0)
        s2 = sum(nums2) + nums2.count(0)
        if s1 > s2:
            return self.minSum(nums2, nums1)
        if s1 == s2:
            return s1
        return -1 if nums1.count(0) == 0 else s2

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(1)

        assert self.minSum([3, 2, 0, 1, 0], [6, 5, 0]) == 12
        assert self.minSum([2, 0, 2, 0], [1, 4]) == -1
