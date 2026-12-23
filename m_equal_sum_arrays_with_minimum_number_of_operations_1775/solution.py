# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1775.Equal%20Sum%20Arrays%20With%20Minimum%20Number%20of%20Operations


class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int]) -> int:
        s1, s2 = sum(nums1), sum(nums2)
        if s1 == s2:
            return 0
        if s1 > s2:
            return self.minOperations(nums2, nums1)
        arr = [6 - v for v in nums1] + [v - 1 for v in nums2]
        d = s2 - s1
        for i, v in enumerate(sorted(arr, reverse=True), 1):
            d -= v
            if d <= 0:
                return i
        return -1

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(1)

        assert self.minOperations([1, 2, 3, 4, 5, 6], [1, 1, 2, 2, 2, 2]) == 3
        assert self.minOperations([1, 1, 1, 1, 1, 1, 1], [6]) == -1
        assert self.minOperations([6, 6], [1]) == 3
