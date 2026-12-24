# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2587.Rearrange%20Array%20to%20Maximize%20Prefix%20Score


class Solution:
    def maxScore(self, nums: list[int]) -> int:
        nums.sort(reverse=True)
        s = 0
        for i, x in enumerate(nums):
            s += x
            if s <= 0:
                return i
        return len(nums)

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.maxScore([2, -1, 0, 1, -3, 3, -3]) == 6
        assert self.maxScore([-2, -3, 0]) == 0
