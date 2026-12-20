# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0275.H-Index%20II


class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        left, right = 0, n
        while left < right:
            mid = (left + right + 1) >> 1
            if citations[n - mid] >= mid:
                left = mid
            else:
                right = mid - 1
        return left

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.hIndex([0, 1, 3, 5, 6]) == 3
        assert self.hIndex([1, 2, 100]) == 2
