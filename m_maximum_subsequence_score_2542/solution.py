# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2542.Maximum%20Subsequence%20Score
from heapq import heappop, heappush


class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        nums = sorted(zip(nums2, nums1), reverse=True)
        q = []
        ans = s = 0
        for a, b in nums:
            s += b
            heappush(q, b)
            if len(q) == k:
                ans = max(ans, s * a)
                s -= heappop(q)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maxScore([1, 3, 3, 2], [2, 1, 3, 4], 3) == 12
        assert self.maxScore([4, 2, 3, 1, 1], [7, 5, 10, 9, 6], 1) == 30
