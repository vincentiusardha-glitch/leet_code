# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0209.Minimum%20Size%20Subarray%20Sum
from itertools import accumulate
from bisect import bisect_left


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        s = list(accumulate(nums, initial=0))
        ans = n + 1
        for i, x in enumerate(s):
            j = bisect_left(s, x + target)
            if j <= n:
                ans = min(ans, j - i)
        return ans if ans <= n else 0

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.minSubArrayLen(7, [2, 3, 1, 2, 4, 3]) == 2
        assert self.minSubArrayLen(4, [1, 4, 4]) == 1
        assert self.minSubArrayLen(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
