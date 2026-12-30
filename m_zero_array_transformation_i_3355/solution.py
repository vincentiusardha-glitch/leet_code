# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3355.Zero%20Array%20Transformation%20I


class Solution:
    def isZeroArray(self, nums: list[int], queries: list[list[int]]) -> bool:
        d = [0] * (len(nums) + 1)
        for l, r in queries:
            d[l] += 1
            d[r + 1] -= 1
        s = 0
        for x, y in zip(nums, d):
            s += y
            if x > s:
                return False
        return True

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(n)

        assert self.isZeroArray([1, 0, 1], [[0, 2]]) == True
        assert self.isZeroArray([4, 3, 2, 1], [[1, 3], [0, 2]]) == False
