# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0713.Subarray%20Product%20Less%20Than%20K


class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        ans = l = 0
        p = 1
        for r, x in enumerate(nums):
            p *= x
            while l <= r and p >= k:
                p //= nums[l]
                l += 1
            ans += r - l + 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.numSubarrayProductLessThanK([10, 5, 2, 6], 100) == 8
        assert self.numSubarrayProductLessThanK([1, 2, 3], 0) == 0
