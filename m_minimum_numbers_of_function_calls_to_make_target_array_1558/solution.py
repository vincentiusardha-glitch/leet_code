# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1558.Minimum%20Numbers%20of%20Function%20Calls%20to%20Make%20Target%20Array


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        return sum(v.bit_count() for v in nums) + max(0, max(nums).bit_length() - 1)

    def run(self):
        # Time Complexity: O(n*log(M))
        # Space Complexity: O(1)

        assert self.minOperations([1, 5]) == 5
        assert self.minOperations([2, 2]) == 3
        assert self.minOperations([4, 2, 5]) == 6
