# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2270.Number%20of%20Ways%20to%20Split%20Array


class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        s = sum(nums)
        ans = t = 0
        for x in nums[:-1]:
            t += x
            ans += t >= s - t
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.waysToSplitArray([10, 4, -8, 7]) == 2
        assert self.waysToSplitArray([2, 3, 1, 0]) == 2
