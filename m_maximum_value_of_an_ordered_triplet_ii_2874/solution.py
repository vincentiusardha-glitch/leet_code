# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2874.Maximum%20Value%20of%20an%20Ordered%20Triplet%20II


class Solution:
    def maximumTripletValue(self, nums: list[int]) -> int:
        ans = mx = mx_diff = 0
        for x in nums:
            ans = max(ans, mx_diff * x)
            mx_diff = max(mx_diff, mx - x)
            mx = max(mx, x)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maximumTripletValue([12, 6, 1, 2, 7]) == 77
        assert self.maximumTripletValue([1, 10, 3, 4, 19]) == 133
        assert self.maximumTripletValue([1, 2, 3]) == 0
