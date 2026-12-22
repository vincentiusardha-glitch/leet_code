# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1144.Decrease%20Elements%20To%20Make%20Array%20Zigzag


class Solution:
    def movesToMakeZigzag(self, nums: list[int]) -> int:
        ans = [0, 0]
        n = len(nums)
        for i in range(2):
            for j in range(i, n, 2):
                d = 0
                if j:
                    d = max(d, nums[j] - nums[j - 1] + 1)
                if j < n - 1:
                    d = max(d, nums[j] - nums[j + 1] + 1)
                ans[i] += d
        return min(ans)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.movesToMakeZigzag([1, 2, 3]) == 2
        assert self.movesToMakeZigzag([9, 6, 1, 6, 2]) == 4
