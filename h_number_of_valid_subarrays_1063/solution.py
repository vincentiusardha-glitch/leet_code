# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1063.Number%20of%20Valid%20Subarrays


class Solution:
    def validSubarrays(self, nums: list[int]) -> int:
        n = len(nums)
        right = [n] * n
        stk = []
        for i in range(n - 1, -1, -1):
            while stk and nums[stk[-1]] >= nums[i]:
                stk.pop()
            if stk:
                right[i] = stk[-1]
            stk.append(i)
        return sum(j - i for i, j in enumerate(right))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.validSubarrays([1, 4, 2, 5, 3]) == 11
        assert self.validSubarrays([3, 2, 1]) == 3
        assert self.validSubarrays([2, 2, 2]) == 6
