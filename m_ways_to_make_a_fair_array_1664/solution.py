# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1664.Ways%20to%20Make%20a%20Fair%20Array


class Solution:
    def waysToMakeFair(self, nums: list[int]) -> int:
        s = sum(nums)
        r0 = sum(nums[::2])
        r = [r0, s - r0]
        l = [0, 0]
        ans = 0
        for i, x in enumerate(nums):
            r[i % 2] -= x
            if l[0] + r[1] == l[1] + r[0]:
                ans += 1
            l[i % 2] += x
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.waysToMakeFair([2, 1, 6, 4]) == 1
        assert self.waysToMakeFair([1, 1, 1]) == 3
        assert self.waysToMakeFair([1, 2, 3]) == 0
