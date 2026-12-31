# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4089.Count%20Subarrays%20With%20Loose%20Bounds


class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        ans = l = 0
        for r, x in enumerate(nums):
            if x < minK or x > maxK:
                l = r + 1
            else:
                ans += r - l + 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countSubarrays([1, 4, 7, 3], 1, 5) == 4
        assert self.countSubarrays([1, 1], 1, 1) == 3
