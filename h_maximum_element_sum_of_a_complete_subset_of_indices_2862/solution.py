# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2862.Maximum%20Element-Sum%20of%20a%20Complete%20Subset%20of%20Indices


class Solution:
    def maximumSum(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for k in range(1, n + 1):
            t = 0
            j = 1
            while k * j * j <= n:
                t += nums[k * j * j - 1]
                j += 1
            ans = max(ans, t)
        return ans

    def run(self):
        # Time Complexity: O(n*sqrt(n))
        # Space Complexity: O(n)

        assert self.maximumSum([8, 7, 3, 5, 7, 2, 4, 9]) == 16
        assert self.maximumSum([8, 10, 3, 8, 1, 13, 7, 9, 4]) == 20
