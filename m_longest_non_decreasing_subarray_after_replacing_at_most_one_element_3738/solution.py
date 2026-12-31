from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        ans = 2
        no_rep = 1
        rep_curr = 1
        rep_prev = 0

        for i in range(1, n):
            curr = nums[i]
            prev = nums[i - 1]

            next_rep_curr = no_rep + 1
            next_no_rep = no_rep + 1 if curr >= prev else 1
            next_rep_prev = 2
            if curr >= prev and rep_prev + 1 > next_rep_prev:
                next_rep_prev = rep_prev + 1
            if i >= 2 and curr >= nums[i - 2] and rep_curr + 1 > next_rep_prev:
                next_rep_prev = rep_curr + 1

            no_rep, rep_curr, rep_prev = next_no_rep, next_rep_curr, next_rep_prev

            if no_rep > ans:
                ans = no_rep
            if rep_curr > ans:
                ans = rep_curr
            if rep_prev > ans:
                ans = rep_prev

        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        test_case = [([1,2,3,1,2], 4), ([2,2,2,2,2], 5)]
        for nums, result in test_case:
            assert self.longestSubarray(nums) == result
