# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0740.Delete%20and%20Earn
from math import inf


class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        mx = -inf
        for num in nums:
            mx = max(mx, num)
        total = [0] * (mx + 1)
        for num in nums:
            total[num] += num
        first = total[0]
        second = max(total[0], total[1])
        for i in range(2, mx + 1):
            cur = max(first + total[i], second)
            first = second
            second = cur
        return second

    def run(self):
        # Time Complexity: O(n+max_value)
        # Space Complexity: O(max_value)

        assert self.deleteAndEarn([3, 4, 2]) == 6
        assert self.deleteAndEarn([2, 2, 3, 3, 3, 4]) == 9
