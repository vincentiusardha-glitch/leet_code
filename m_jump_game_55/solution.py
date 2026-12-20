# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0055.Jump%20Game


class Solution:
    def canJump(self, nums: list[int]) -> bool:
        mx = 0
        for i, x in enumerate(nums):
            if mx < i:
                return False
            mx = max(mx, i + x)
        return True

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.canJump([2, 3, 1, 1, 4]) == True
        assert self.canJump([3, 2, 1, 0, 4]) == False
