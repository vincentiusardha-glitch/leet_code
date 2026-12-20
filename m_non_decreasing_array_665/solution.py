# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0665.Non-decreasing%20Array
from itertools import pairwise


class Solution:
    def checkPossibility(self, nums: list[int]) -> bool:
        def is_sorted(nums: list[int]) -> bool:
            return all(a <= b for a, b in pairwise(nums))

        n = len(nums)
        for i in range(n - 1):
            a, b = nums[i], nums[i + 1]
            if a > b:
                nums[i] = b
                if is_sorted(nums):
                    return True
                nums[i] = nums[i + 1] = a
                return is_sorted(nums)
        return True

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.checkPossibility([4, 2, 3]) == True
        assert self.checkPossibility([4, 2, 1]) == False
