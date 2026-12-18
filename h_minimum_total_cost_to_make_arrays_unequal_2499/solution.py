# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2499.Minimum%20Total%20Cost%20to%20Make%20Arrays%20Unequal
from collections import Counter


class Solution:
    def minimumTotalCost(self, nums1: list[int], nums2: list[int]) -> int:
        ans = same = 0
        cnt = Counter()
        for i, (a, b) in enumerate(zip(nums1, nums2)):
            if a == b:
                same += 1
                ans += i
                cnt[a] += 1

        m = lead = 0
        for k, v in cnt.items():
            if v * 2 > same:
                m = v * 2 - same
                lead = k
                break
        for i, (a, b) in enumerate(zip(nums1, nums2)):
            if m and a != b and a != lead and b != lead:
                ans += i
                m -= 1
        return -1 if m else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumTotalCost([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]) == 10
        assert self.minimumTotalCost([2, 2, 2, 1, 3], [1, 2, 2, 3, 3]) == 10
        assert self.minimumTotalCost([1, 2, 2], [1, 2, 2]) == -1
