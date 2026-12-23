# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1760.Minimum%20Limit%20of%20Balls%20in%20a%20Bag
from bisect import bisect_left


class Solution:
    def minimumSize(self, nums: list[int], maxOperations: int) -> int:
        def check(mx: int) -> bool:
            return sum((x - 1) // mx for x in nums) <= maxOperations

        return bisect_left(range(1, max(nums) + 1), True, key=check) + 1

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(1)

        assert self.minimumSize([9], 2) == 3
        assert self.minimumSize([2, 4, 8, 2], 4) == 2
