# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3719.Longest%20Balanced%20Subarray%20I


class Solution:
    def longestBalanced(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            cnt = [0, 0]
            vis = set()
            for j in range(i, n):
                if nums[j] not in vis:
                    cnt[nums[j] & 1] += 1
                    vis.add(nums[j])
                if cnt[0] == cnt[1]:
                    ans = max(ans, j - i + 1)
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.longestBalanced([2, 5, 4, 3]) == 4
        assert self.longestBalanced([3, 2, 2, 5, 4]) == 5
        assert self.longestBalanced([1, 2, 3, 2]) == 3
