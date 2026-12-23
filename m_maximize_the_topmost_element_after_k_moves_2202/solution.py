# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2202.Maximize%20the%20Topmost%20Element%20After%20K%20Moves


class Solution:
    def maximumTop(self, nums: list[int], k: int) -> int:
        if k == 0:
            return nums[0]
        n = len(nums)
        if n == 1:
            if k % 2:
                return -1
            return nums[0]
        ans = max(nums[: k - 1], default=-1)
        if k < n:
            ans = max(ans, nums[k])
        return ans

    def run(self):
        # Time Complexity: O(min(k,n))
        # Space Complexity: O(min(k,n))

        assert self.maximumTop([5, 2, 2, 4, 0, 6], 4) == 5
        assert self.maximumTop([2], 1) == -1
