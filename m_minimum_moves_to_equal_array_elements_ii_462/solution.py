# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0462.Minimum%20Moves%20to%20Equal%20Array%20Elements%20II


class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        k = nums[len(nums) >> 1]
        return sum(abs(v - k) for v in nums)

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.minMoves2([1, 2, 3]) == 2
        assert self.minMoves2([1, 10, 2, 9]) == 16
