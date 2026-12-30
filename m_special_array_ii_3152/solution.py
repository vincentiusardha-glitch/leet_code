# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3152.Special%20Array%20II


class Solution:
    def isArraySpecial(self, nums: list[int], queries: list[list[int]]) -> list[bool]:
        n = len(nums)
        d = list(range(n))
        for i in range(1, n):
            if nums[i] % 2 != nums[i - 1] % 2:
                d[i] = d[i - 1]
        return [d[t] <= f for f, t in queries]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.isArraySpecial([3, 4, 1, 2, 6], [[0, 4]]) == [False]
        assert self.isArraySpecial([4, 3, 1, 6], [[0, 2], [2, 3]]) == [False, True]
