# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2811.Check%20if%20it%20is%20Possible%20to%20Split%20Array
from functools import cache
from itertools import accumulate


class Solution:
    def canSplitArray(self, nums: list[int], m: int) -> bool:
        @cache
        def dfs(i: int, j: int) -> bool:
            if i == j:
                return True
            for k in range(i, j):
                a = k == i or s[k + 1] - s[i] >= m
                b = k == j - 1 or s[j + 1] - s[k + 1] >= m
                if a and b and dfs(i, k) and dfs(k + 1, j):
                    return True
            return False

        s = list(accumulate(nums, initial=0))
        return dfs(0, len(nums) - 1)

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^2)

        assert self.canSplitArray([2, 2, 1], 4) == True
        assert self.canSplitArray([2, 1, 3], 5) == False
        assert self.canSplitArray([2, 3, 3, 2, 3], 6) == True
