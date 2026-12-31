# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3201.Find%20the%20Maximum%20Length%20of%20Valid%20Subsequence%20I


class Solution:
    def maximumLength(self, nums: list[int]) -> int:
        k = 2
        f = [[0] * k for _ in range(k)]
        ans = 0
        for x in nums:
            x %= k
            for j in range(k):
                y = (j - x + k) % k
                f[x][y] = f[y][x] + 1
                ans = max(ans, f[x][y])
        return ans

    def run(self):
        # Time Complexity: O(nk)
        # Space Complexity: O(k^2)

        assert self.maximumLength([1, 2, 3, 4]) == 4
        assert self.maximumLength([1, 2, 1, 1, 2, 1, 2]) == 6
        assert self.maximumLength([1, 3]) == 2
