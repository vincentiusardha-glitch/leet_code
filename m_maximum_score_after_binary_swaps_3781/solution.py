# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3781.Maximum%20Score%20After%20Binary%20Swaps
from heapq import heappop, heappush


class Solution:
    def maximumScore(self, nums: list[int], s: str) -> int:
        ans = 0
        pq = []
        for x, c in zip(nums, s):
            heappush(pq, -x)
            if c == "1":
                ans -= heappop(pq)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maximumScore([2, 1, 5, 2, 3], '01010') == 7
        assert self.maximumScore([4, 7, 2, 9], '0000') == 0
