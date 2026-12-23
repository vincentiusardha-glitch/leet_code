# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1877.Minimize%20Maximum%20Pair%20Sum%20in%20Array


class Solution:
    def minPairSum(self, nums: list[int]) -> int:
        nums.sort()
        return max(x + nums[-i - 1] for i, x in enumerate(nums[: len(nums) >> 1]))

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.minPairSum([3, 5, 2, 3]) == 7
        assert self.minPairSum([3, 5, 4, 2, 4, 6]) == 8
