# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3698.Split%20Array%20With%20Minimum%20Difference
from math import inf
from itertools import accumulate


class Solution:
    def splitArray(self, nums: list[int]) -> int:
        s = list(accumulate(nums))
        n = len(nums)
        f = [True] * n
        for i in range(1, n):
            f[i] = f[i - 1]
            if nums[i] <= nums[i - 1]:
                f[i] = False
        g = [True] * n
        for i in range(n - 2, -1, -1):
            g[i] = g[i + 1]
            if nums[i] <= nums[i + 1]:
                g[i] = False
        ans = inf
        for i in range(n - 1):
            if f[i] and g[i + 1]:
                s1 = s[i]
                s2 = s[n - 1] - s[i]
                ans = min(ans, abs(s1 - s2))
        return ans if ans < inf else -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.splitArray([1, 3, 2]) == 2
        assert self.splitArray([1, 2, 4, 3]) == 4
        assert self.splitArray([3, 1, 2]) == -1
