# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2104.Sum%20of%20Subarray%20Ranges


class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans, n = 0, len(nums)
        for i in range(n - 1):
            mi = mx = nums[i]
            for j in range(i + 1, n):
                mi = min(mi, nums[j])
                mx = max(mx, nums[j])
                ans += mx - mi
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(1)

        assert self.subArrayRanges([1, 2, 3]) == 4
        assert self.subArrayRanges([1, 3, 3]) == 4
        assert self.subArrayRanges([4, -2, -3, 4, 1]) == 59
