# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3388.Count%20Beautiful%20Splits%20in%20an%20Array


class Solution:
    def beautifulSplits(self, nums: list[int]) -> int:
        n = len(nums)
        lcp = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(n - 1, i - 1, -1):
                if nums[i] == nums[j]:
                    lcp[i][j] = lcp[i + 1][j + 1] + 1
        ans = 0
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                a = i <= j - i and lcp[0][i] >= i
                b = j - i <= n - j and lcp[i][j] >= j - i
                ans += int(a or b)
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.beautifulSplits([1, 1, 2, 1]) == 2
        assert self.beautifulSplits([1, 2, 3, 4]) == 0
