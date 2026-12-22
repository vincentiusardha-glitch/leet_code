# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0775.Global%20and%20Local%20Inversions


class Solution:
    def isIdealPermutation(self, nums: list[int]) -> bool:
        mx = 0
        for i in range(2, len(nums)):
            if (mx := max(mx, nums[i - 2])) > nums[i]:
                return False
        return True

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.isIdealPermutation([1, 0, 2]) == True
        assert self.isIdealPermutation([1, 2, 0]) == False
