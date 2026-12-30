# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3819.Rotate%20Non%20Negative%20Elements


class Solution:
    def rotateElements(self, nums: list[int], k: int) -> list[int]:
        t = [x for x in nums if x >= 0]
        m = len(t)
        d = [0] * m
        for i, x in enumerate(t):
            d[((i - k) % m + m) % m] = x
        j = 0
        for i, x in enumerate(nums):
            if x >= 0:
                nums[i] = d[j]
                j += 1
        return nums

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(m)

        assert self.rotateElements([1, -2, 3, -4], 3) == [3, -2, 1, -4]
        assert self.rotateElements([-3, -2, 7], 1) == [-3, -2, 7]
        assert self.rotateElements([5, 4, -9, 6], 2) == [6, 5, -9, 4]
