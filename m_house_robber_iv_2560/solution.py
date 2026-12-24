# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2560.House%20Robber%20IV
from bisect import bisect_left


class Solution:
    def minCapability(self, nums: list[int], k: int) -> int:
        def f(x):
            cnt, j = 0, -2
            for i, v in enumerate(nums):
                if v > x or i == j + 1:
                    continue
                cnt += 1
                j = i
            return cnt >= k

        return bisect_left(range(max(nums) + 1), True, key=f)

    def run(self):
        # Time Complexity: O(nlog(m))
        # Space Complexity: O(1)

        assert self.minCapability([2, 3, 5, 9], 2) == 5
        assert self.minCapability([2, 7, 9, 3, 1], 2) == 2
