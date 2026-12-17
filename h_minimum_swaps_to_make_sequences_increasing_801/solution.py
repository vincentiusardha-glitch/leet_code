class Solution:
    def minSwap(self, nums1: list[int], nums2: list[int]) -> int:
        keep, swap = 0, 1
        for i in range(1, len(nums1)):
            a = b = len(nums1) + 1
            if nums1[i] > nums1[i - 1] and nums2[i] > nums2[i - 1]:
                a, b = keep, swap + 1
            if nums1[i] > nums2[i - 1] and nums2[i] > nums1[i - 1]:
                a, b = min(a, swap), min(b, keep + 1)
            keep, swap = a, b
        return min(keep, swap)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minSwap([1, 3, 5, 4], [1, 2, 3, 7]) == 1
        assert self.minSwap([1, 2], [2, 3]) == 0
        assert self.minSwap([0, 3, 5, 8, 9], [2, 1, 4, 6, 9]) == 1
