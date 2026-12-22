# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1283.Find%20the%20Smallest%20Divisor%20Given%20a%20Threshold
from bisect import bisect_left


class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        def f(v: int) -> bool:
            v += 1
            return sum((x + v - 1) // v for x in nums) <= threshold

        return bisect_left(range(max(nums)), True, key=f) + 1

    def run(self):
        # Time Complexity: O(n*log(max_value))
        # Space Complexity: O(1)

        assert self.smallestDivisor([1, 2, 5, 9], 6) == 5
        assert self.smallestDivisor([44, 22, 33, 11, 1], 5) == 44
