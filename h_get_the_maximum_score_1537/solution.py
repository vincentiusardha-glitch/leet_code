# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1537.Get%20the%20Maximum%20Score


class Solution:
    def maxSum(self, nums1: list[int], nums2: list[int]) -> int:
        mod = 10**9 + 7
        m, n = len(nums1), len(nums2)
        i = j = 0
        f = g = 0
        while i < m or j < n:
            if i == m:
                g += nums2[j]
                j += 1
            elif j == n:
                f += nums1[i]
                i += 1
            elif nums1[i] < nums2[j]:
                f += nums1[i]
                i += 1
            elif nums1[i] > nums2[j]:
                g += nums2[j]
                j += 1
            else:
                f = g = max(f, g) + nums1[i]
                i += 1
                j += 1
        return max(f, g) % mod

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(m+n)

        assert self.maxSum([2, 4, 5, 8, 10], [4, 6, 8, 9]) == 30
        assert self.maxSum([1, 3, 5, 7, 9], [3, 5, 100]) == 109
        assert self.maxSum([1, 2, 3, 4, 5], [6, 7, 8, 9, 10]) == 40
