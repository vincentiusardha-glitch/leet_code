# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0287.Find%20the%20Duplicate%20Number
from bisect import bisect_left


class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        def f(x: int) -> bool:
            return sum(v <= x for v in nums) > x

        return bisect_left(range(len(nums)), True, key=f)

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(1)

        assert self.findDuplicate([1, 3, 4, 2, 2]) == 2
        assert self.findDuplicate([3, 1, 3, 4, 2]) == 3
        assert self.findDuplicate([3, 3, 3, 3, 3]) == 3
