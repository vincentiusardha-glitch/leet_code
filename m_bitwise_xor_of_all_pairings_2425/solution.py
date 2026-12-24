# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2425.Bitwise%20XOR%20of%20All%20Pairings


class Solution:
    def xorAllNums(self, nums1: list[int], nums2: list[int]) -> int:
        ans = 0
        if len(nums2) & 1:
            for v in nums1:
                ans ^= v
        if len(nums1) & 1:
            for v in nums2:
                ans ^= v
        return ans

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(1)

        assert self.xorAllNums([2, 1, 3], [10, 2, 5, 0]) == 13
        assert self.xorAllNums([1, 2], [3, 4]) == 0
