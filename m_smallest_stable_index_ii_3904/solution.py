# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3904.Smallest%20Stable%20Index%20II


class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        right = [nums[-1]] * n
        for i in range(n - 2, -1, -1):
            right[i] = min(right[i + 1], nums[i])
        left = 0
        for i, x in enumerate(nums):
            left = max(left, x)
            if left - right[i] <= k:
                return i
        return -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.firstStableIndex([5, 0, 1, 4], 3) == 3
        assert self.firstStableIndex([3, 2, 1], 1) == -1
        assert self.firstStableIndex([0], 0) == 0
