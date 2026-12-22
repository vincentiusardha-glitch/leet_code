# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0945.Minimum%20Increment%20to%20Make%20Array%20Unique


class Solution:
    def minIncrementForUnique(self, nums: list[int]) -> int:
        nums.sort()
        ans, y = 0, -1
        for x in nums:
            y = max(y + 1, x)
            ans += y - x
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.minIncrementForUnique([1, 2, 2]) == 1
        assert self.minIncrementForUnique([3, 2, 1, 2, 1, 7]) == 6
