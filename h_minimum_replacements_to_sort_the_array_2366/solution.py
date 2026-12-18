# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2366.Minimum%20Replacements%20to%20Sort%20the%20Array


class Solution:
    def minimumReplacement(self, nums: list[int]) -> int:
        ans = 0
        n = len(nums)
        mx = nums[-1]
        for i in range(n - 2, -1, -1):
            if nums[i] <= mx:
                mx = nums[i]
                continue
            k = (nums[i] + mx - 1) // mx
            ans += k - 1
            mx = nums[i] // k
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumReplacement([3, 9, 3]) == 2
        assert self.minimumReplacement([1, 2, 3, 4, 5]) == 0
