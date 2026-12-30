# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3255.Find%20the%20Power%20of%20K-Size%20Subarrays%20II


class Solution:
    def resultsArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        f = [1] * n
        for i in range(1, n):
            if nums[i] == nums[i - 1] + 1:
                f[i] = f[i - 1] + 1
        return [nums[i] if f[i] >= k else -1 for i in range(k - 1, n)]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.resultsArray([1, 2, 3, 4, 3, 2, 5], 3) == [3, 4, -1, -1, -1]
        assert self.resultsArray([2, 2, 2, 2, 2], 4) == [-1, -1]
        assert self.resultsArray([3, 2, 3, 2, 3, 2], 2) == [-1, 3, -1, 3, -1]
