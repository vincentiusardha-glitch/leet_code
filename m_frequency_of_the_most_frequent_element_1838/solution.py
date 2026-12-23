# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1838.Frequency%20of%20the%20Most%20Frequent%20Element
from itertools import accumulate


class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        def check(m: int) -> bool:
            for i in range(m, n + 1):
                if nums[i - 1] * m - (s[i] - s[i - m]) <= k:
                    return True
            return False

        n = len(nums)
        nums.sort()
        s = list(accumulate(nums, initial=0))
        l, r = 1, n
        while l < r:
            mid = (l + r + 1) >> 1
            if check(mid):
                l = mid
            else:
                r = mid - 1
        return l

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maxFrequency([1, 2, 4], 5) == 3
        assert self.maxFrequency([1, 4, 8, 13], 5) == 2
        assert self.maxFrequency([3, 9, 6], 2) == 1
