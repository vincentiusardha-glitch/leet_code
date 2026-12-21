# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0795.Number%20of%20Subarrays%20with%20Bounded%20Maximum


class Solution:
    def numSubarrayBoundedMax(self, nums: list[int], left: int, right: int) -> int:
        def f(x):
            cnt = t = 0
            for v in nums:
                t = 0 if v > x else t + 1
                cnt += t
            return cnt

        return f(right) - f(left - 1)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.numSubarrayBoundedMax([2, 1, 4, 3], 2, 3) == 3
        assert self.numSubarrayBoundedMax([2, 9, 2, 5, 6], 2, 8) == 7
