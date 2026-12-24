# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2216.Minimum%20Deletions%20to%20Make%20Array%20Beautiful


class Solution:
    def minDeletion(self, nums: list[int]) -> int:
        n = len(nums)
        i = ans = 0
        while i < n - 1:
            if nums[i] == nums[i + 1]:
                ans += 1
                i += 1
            else:
                i += 2
        ans += (n - ans) % 2
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minDeletion([1, 1, 2, 3, 5]) == 1
        assert self.minDeletion([1, 1, 2, 2, 3, 3]) == 2
