# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2501.Longest%20Square%20Streak%20in%20an%20Array


class Solution:
    def longestSquareStreak(self, nums: list[int]) -> int:
        s = set(nums)
        ans = -1
        for x in nums:
            t = 0
            while x in s:
                x *= x
                t += 1
            if t > 1:
                ans = max(ans, t)
        return ans

    def run(self):
        # Time Complexity: O(n*loglog(M))
        # Space Complexity: O(n)

        assert self.longestSquareStreak([4, 3, 6, 16, 8, 2]) == 3
        assert self.longestSquareStreak([2, 3, 5, 6, 7]) == -1
