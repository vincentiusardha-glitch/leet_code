# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2875.Minimum%20Size%20Subarray%20in%20Infinite%20Array
from math import inf


class Solution:
    def minSizeSubarray(self, nums: list[int], target: int) -> int:
        s = sum(nums)
        n = len(nums)
        a = 0
        if target > s:
            a = n * (target // s)
            target -= target // s * s
        if target == s:
            return n
        pos = {0: -1}
        pre = 0
        b = inf
        for i, x in enumerate(nums):
            pre += x
            if (t := pre - target) in pos:
                b = min(b, i - pos[t])
            if (t := pre - (s - target)) in pos:
                b = min(b, n - (i - pos[t]))
            pos[pre] = i
        return -1 if b == inf else a + b

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minSizeSubarray([1, 2, 3], 5) == 2
        assert self.minSizeSubarray([1, 1, 1, 2, 3], 4) == 2
        assert self.minSizeSubarray([2, 4, 6, 8], 3) == -1
