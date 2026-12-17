class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        left, right = 0, m
        half = (m + n + 1) // 2
        while left <= right:
            i = (left + right) // 2
            j = half - i
            a = nums1[i - 1] if i else float('-inf')
            b = nums1[i] if i < m else float('inf')
            c = nums2[j - 1] if j else float('-inf')
            d = nums2[j] if j < n else float('inf')
            if a <= d and c <= b:
                if (m + n) % 2:
                    return float(max(a, c))
                return (max(a, c) + min(b, d)) / 2
            if a > d:
                right = i - 1
            else:
                left = i + 1
        raise ValueError("Invalid input")

    def run(self):
        # Time Complexity: O(log(min(m, n)))
        # Space Complexity: O(1)
        test_case = [
            ([1,3], [2], 2.0),
            ([1,2], [3,4], 2.5),
            ([], [1], 1.0),
        ]
        for nums1, nums2, result in test_case:
            assert self.findMedianSortedArrays(nums1, nums2) == result
