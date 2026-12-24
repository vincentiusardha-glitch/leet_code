# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2208.Minimum%20Operations%20to%20Halve%20Array%20Sum
from heapq import heappop, heappush


class Solution:
    def halveArray(self, nums: list[int]) -> int:
        s = sum(nums) / 2
        pq = []
        for x in nums:
            heappush(pq, -x)
        ans = 0
        while s > 0:
            t = -heappop(pq) / 2
            s -= t
            heappush(pq, -t)
            ans += 1
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.halveArray([5, 19, 8, 1]) == 3
        assert self.halveArray([3, 8, 20]) == 3
