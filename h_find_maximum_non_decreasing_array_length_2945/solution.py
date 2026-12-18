# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2945.Find%20Maximum%20Non-decreasing%20Array%20Length
from itertools import accumulate
from bisect import bisect_left


class Solution:
    def findMaximumLength(self, nums: list[int]) -> int:
        n = len(nums)
        s = list(accumulate(nums, initial=0))
        f = [0] * (n + 1)
        pre = [0] * (n + 2)
        for i in range(1, n + 1):
            pre[i] = max(pre[i], pre[i - 1])
            f[i] = f[pre[i]] + 1
            j = bisect_left(s, s[i] * 2 - s[pre[i]])
            pre[j] = i
        return f[n]

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.findMaximumLength([5, 2, 2]) == 1
        assert self.findMaximumLength([1, 2, 3, 4]) == 4
        assert self.findMaximumLength([4, 3, 2, 6]) == 3
