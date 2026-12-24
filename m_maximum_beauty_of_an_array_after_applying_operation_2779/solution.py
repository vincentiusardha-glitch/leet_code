# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2779.Maximum%20Beauty%20of%20an%20Array%20After%20Applying%20Operation
from itertools import accumulate


class Solution:
    def maximumBeauty(self, nums: list[int], k: int) -> int:
        m = max(nums) + k * 2 + 2
        d = [0] * m
        for x in nums:
            d[x] += 1
            d[x + k * 2 + 1] -= 1
        return max(accumulate(d))

    def run(self):
        # Time Complexity: O(M+2k+n)
        # Space Complexity: O(M+2k)

        assert self.maximumBeauty([4, 6, 1, 2], 2) == 3
        assert self.maximumBeauty([1, 1, 1, 1], 10) == 4
