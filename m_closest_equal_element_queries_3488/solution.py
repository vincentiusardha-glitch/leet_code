# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3488.Closest%20Equal%20Element%20Queries


class Solution:
    def solveQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        n = len(nums)
        m = n << 1
        d = [m] * m
        left = {}
        for i in range(m):
            x = nums[i % n]
            if x in left:
                d[i] = min(d[i], i - left[x])
            left[x] = i
        right = {}
        for i in range(m - 1, -1, -1):
            x = nums[i % n]
            if x in right:
                d[i] = min(d[i], right[x] - i)
            right[x] = i
        for i in range(n):
            d[i] = min(d[i], d[i + n])
        return [-1 if d[i] >= n else d[i] for i in queries]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.solveQueries([1, 3, 1, 4, 1, 3, 2], [0, 3, 5]) == [2, -1, 3]
        assert self.solveQueries([1, 2, 3, 4], [0, 1, 2, 3]) == [-1, -1, -1, -1]
