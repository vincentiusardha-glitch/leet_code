# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4117.Minimum%20Range%20After%20Sum%20Operations


class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        nums = [a, b, c]
        nums.sort()
        return min(nums[2] - nums[0], nums[1])

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.minRange(9, 2, 5) == 5
        assert self.minRange(5, 7, 6) == 2
        assert self.minRange(3, 3, 3) == 0
