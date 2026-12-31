# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4107.Count%20Valid%20Suffix%20Sorts%20I
from collections import defaultdict


class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> int:
        diff = defaultdict(int)
        for x in nums:
            diff[x] += 1
        for x in target:
            diff[x] -= 1
            if diff[x] < 0:
                return 0

        n = len(nums)
        max_i = n - 1
        for i, (x, y) in enumerate(zip(nums, target)):
            if x != y:
                max_i = i
                break

        min_i = 0
        for i in range(n - 1, 0, -1):
            if target[i - 1] < target[i]:
                min_i = i
                break

        return max(max_i - min_i + 1, 0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countSuffix([1, 2, 3], [3, 2, 1]) == 1
        assert self.countSuffix([1, 5, 6, 4, 6], [1, 5, 6, 6, 4]) == 2
        assert self.countSuffix([7, 6, 8], [8, 6, 7]) == 0
