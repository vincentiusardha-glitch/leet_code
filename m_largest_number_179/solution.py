# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0179.Largest%20Number
from functools import cmp_to_key


class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        nums = [str(v) for v in nums]
        nums.sort(key=cmp_to_key(lambda a, b: 1 if a + b < b + a else -1))
        return "0" if nums[0] == "0" else "".join(nums)

    def run(self):
        # Time Complexity: O(n*k*log(n))
        # Space Complexity: O(n*k)

        assert self.largestNumber([10, 2]) == '210'
        assert self.largestNumber([3, 30, 34, 5, 9]) == '9534330'
