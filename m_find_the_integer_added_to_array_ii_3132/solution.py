# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3132.Find%20the%20Integer%20Added%20to%20Array%20II
from math import inf


class Solution:
    def minimumAddedInteger(self, nums1: list[int], nums2: list[int]) -> int:
        def f(x: int) -> bool:
            i = j = cnt = 0
            while i < len(nums1) and j < len(nums2):
                if nums2[j] - nums1[i] != x:
                    cnt += 1
                else:
                    j += 1
                i += 1
            return cnt <= 2

        nums1.sort()
        nums2.sort()
        ans = inf
        for i in range(3):
            x = nums2[0] - nums1[i]
            if f(x):
                ans = min(ans, x)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.minimumAddedInteger([4, 20, 16, 12, 8], [14, 18, 10]) == -2
        assert self.minimumAddedInteger([3, 5, 5, 3], [7, 7]) == 2
