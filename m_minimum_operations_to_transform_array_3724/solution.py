# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3724.Minimum%20Operations%20to%20Transform%20Array
from math import inf


class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int]) -> int:
        ans = 1
        ok = False
        d = inf
        for x, y in zip(nums1, nums2):
            if x < y:
                x, y = y, x
            ans += x - y
            d = min(d, abs(x - nums2[-1]), abs(y - nums2[-1]))
            ok = ok or y <= nums2[-1] <= x
        if not ok:
            ans += d
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minOperations([2, 8], [1, 7, 3]) == 4
        assert self.minOperations([1, 3, 6], [2, 4, 5, 3]) == 4
        assert self.minOperations([2], [3, 4]) == 3
