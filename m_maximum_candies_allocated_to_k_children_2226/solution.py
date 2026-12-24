# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2226.Maximum%20Candies%20Allocated%20to%20K%20Children


class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        l, r = 0, max(candies)
        while l < r:
            mid = (l + r + 1) >> 1
            if sum(x // mid for x in candies) >= k:
                l = mid
            else:
                r = mid - 1
        return l

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(1)

        assert self.maximumCandies([5, 8, 6], 3) == 5
        assert self.maximumCandies([2, 5], 11) == 0
