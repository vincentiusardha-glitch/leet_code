# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0456.132%20Pattern
from math import inf


class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        vk = -inf
        stk = []
        for x in nums[::-1]:
            if x < vk:
                return True
            while stk and stk[-1] < x:
                vk = stk.pop()
            stk.append(x)
        return False

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.find132pattern([1, 2, 3, 4]) == False
        assert self.find132pattern([3, 1, 4, 2]) == True
        assert self.find132pattern([-1, 3, 2, 0]) == True
