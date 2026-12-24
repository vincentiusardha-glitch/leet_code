# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2233.Maximum%20Product%20After%20K%20Increments
from functools import reduce
from heapq import heapify, heapreplace


class Solution:
    def maximumProduct(self, nums: list[int], k: int) -> int:
        heapify(nums)
        for _ in range(k):
            heapreplace(nums, nums[0] + 1)
        mod = 10**9 + 7
        return reduce(lambda x, y: x * y % mod, nums)

    def run(self):
        # Time Complexity: O((n+k)*log(n+1))
        # Space Complexity: O(n)

        assert self.maximumProduct([0, 4], 5) == 20
        assert self.maximumProduct([6, 3, 3, 2], 2) == 216
