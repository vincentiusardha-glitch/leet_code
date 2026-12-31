# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3847.Find%20the%20Score%20Difference%20in%20a%20Game


class Solution:
    def scoreDifference(self, nums: list[int]) -> int:
        ans, k = 0, 1
        for i, x in enumerate(nums):
            if x % 2:
                k *= -1
            if i % 6 == 5:
                k *= -1
            ans += k * x
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.scoreDifference([1, 2, 3]) == 0
        assert self.scoreDifference([2, 4, 2, 1, 2, 1]) == 4
        assert self.scoreDifference([1]) == -1
