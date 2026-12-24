# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2971.Find%20Polygon%20With%20the%20Largest%20Perimeter
from itertools import accumulate


class Solution:
    def largestPerimeter(self, nums: list[int]) -> int:
        nums.sort()
        s = list(accumulate(nums, initial=0))
        ans = -1
        for k in range(3, len(nums) + 1):
            if s[k - 1] > nums[k - 1]:
                ans = max(ans, s[k])
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.largestPerimeter([5, 5, 5]) == 15
        assert self.largestPerimeter([1, 12, 1, 2, 5, 50, 3]) == 12
        assert self.largestPerimeter([5, 5, 50]) == -1
