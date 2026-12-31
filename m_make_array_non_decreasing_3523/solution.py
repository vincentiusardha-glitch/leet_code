# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3523.Make%20Array%20Non-decreasing


class Solution:
    def maximumPossibleSize(self, nums: list[int]) -> int:
        ans = mx = 0
        for x in nums:
            if mx <= x:
                ans += 1
                mx = x
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumPossibleSize([4, 2, 5, 3, 5]) == 3
        assert self.maximumPossibleSize([1, 2, 3]) == 3
