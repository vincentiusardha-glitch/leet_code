# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1673.Find%20the%20Most%20Competitive%20Subsequence


class Solution:
    def mostCompetitive(self, nums: list[int], k: int) -> list[int]:
        stk = []
        n = len(nums)
        for i, v in enumerate(nums):
            while stk and stk[-1] > v and len(stk) + n - i > k:
                stk.pop()
            if len(stk) < k:
                stk.append(v)
        return stk

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(k)

        assert self.mostCompetitive([3, 5, 2, 6], 2) == [2, 6]
        assert self.mostCompetitive([2, 4, 3, 3, 5, 4, 9, 6], 4) == [2, 3, 3, 4]
