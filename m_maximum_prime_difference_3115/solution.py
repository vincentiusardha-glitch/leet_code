# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3115.Maximum%20Prime%20Difference
from math import sqrt


class Solution:
    def maximumPrimeDifference(self, nums: list[int]) -> int:
        def is_prime(x: int) -> bool:
            if x < 2:
                return False
            return all(x % i for i in range(2, int(sqrt(x)) + 1))

        for i, x in enumerate(nums):
            if is_prime(x):
                for j in range(len(nums) - 1, i - 1, -1):
                    if is_prime(nums[j]):
                        return j - i

    def run(self):
        # Time Complexity: O(nsqrt{M})
        # Space Complexity: O(1)

        assert self.maximumPrimeDifference([4, 2, 9, 5, 3]) == 3
        assert self.maximumPrimeDifference([4, 8, 2, 8]) == 0
