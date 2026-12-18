# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2702.Minimum%20Operations%20to%20Make%20Numbers%20Non-positive
from math import ceil


class Solution:
    def minOperations(self, nums: list[int], x: int, y: int) -> int:
        def check(t: int) -> bool:
            cnt = 0
            for v in nums:
                if v > t * y:
                    cnt += ceil((v - t * y) / (x - y))
            return cnt <= t

        l, r = 0, max(nums)
        while l < r:
            mid = (l + r) >> 1
            if check(mid):
                r = mid
            else:
                l = mid + 1
        return l

    def run(self):
        # Time Complexity: O(n* log V)
        # Space Complexity: O(n)

        assert self.minOperations([3, 4, 1, 7, 6], 4, 2) == 3
        assert self.minOperations([1, 2, 1], 2, 1) == 1
