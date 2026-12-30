# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3282.Reach%20End%20of%20Array%20With%20Max%20Score


class Solution:
    def findMaximumScore(self, nums: list[int]) -> int:
        ans = mx = 0
        for x in nums[:-1]:
            mx = max(mx, x)
            ans += mx
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.findMaximumScore([1, 3, 1, 5]) == 7
        assert self.findMaximumScore([4, 3, 1, 3, 2]) == 16
