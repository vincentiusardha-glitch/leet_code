# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2439.Minimize%20Maximum%20of%20Array


class Solution:
    def minimizeArrayValue(self, nums: list[int]) -> int:
        def check(mx):
            d = 0
            for x in nums[:0:-1]:
                d = max(0, d + x - mx)
            return nums[0] + d <= mx

        left, right = 0, max(nums)
        while left < right:
            mid = (left + right) >> 1
            if check(mid):
                right = mid
            else:
                left = mid + 1
        return left

    def run(self):
        # Time Complexity: O(n*log(M))
        # Space Complexity: O(n)

        assert self.minimizeArrayValue([3, 7, 1, 6]) == 5
        assert self.minimizeArrayValue([10, 1]) == 10
