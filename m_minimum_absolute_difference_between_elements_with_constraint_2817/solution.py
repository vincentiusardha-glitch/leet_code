# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2817.Minimum%20Absolute%20Difference%20Between%20Elements%20With%20Constraint
from math import inf
from sortedcontainers import SortedList
from bisect import bisect_left


class Solution:
    def minAbsoluteDifference(self, nums: list[int], x: int) -> int:
        sl = SortedList()
        ans = inf
        for i in range(x, len(nums)):
            sl.add(nums[i - x])
            j = bisect_left(sl, nums[i])
            if j < len(sl):
                ans = min(ans, sl[j] - nums[i])
            if j:
                ans = min(ans, nums[i] - sl[j - 1])
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.minAbsoluteDifference([4, 3, 2, 4], 2) == 0
        assert self.minAbsoluteDifference([5, 3, 2, 10, 15], 1) == 1
        assert self.minAbsoluteDifference([1, 2, 3, 4], 3) == 3
