# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3634.Minimum%20Removals%20to%20Balance%20Array
from bisect import bisect_right


class Solution:
    def minRemoval(self, nums: list[int], k: int) -> int:
        nums.sort()
        cnt = 0
        for i, x in enumerate(nums):
            j = bisect_right(nums, k * x)
            cnt = max(cnt, j - i)
        return len(nums) - cnt

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.minRemoval([2, 1, 5], 2) == 1
        assert self.minRemoval([1, 6, 2, 9], 3) == 2
        assert self.minRemoval([4, 6], 2) == 0
