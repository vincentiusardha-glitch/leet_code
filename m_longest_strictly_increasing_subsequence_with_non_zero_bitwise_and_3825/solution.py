# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3825.Longest%20Strictly%20Increasing%20Subsequence%20With%20Non-Zero%20Bitwise%20AND
from bisect import bisect_left


class Solution:
    def longestSubsequence(self, nums: list[int]) -> int:
        def lis(arr: list[int]) -> int:
            g = []
            for x in arr:
                j = bisect_left(g, x)
                if j == len(g):
                    g.append(x)
                else:
                    g[j] = x
            return len(g)

        ans = 0
        m = max(nums).bit_length()
        for i in range(m):
            arr = [x for x in nums if x >> i & 1]
            ans = max(ans, lis(arr))
        return ans

    def run(self):
        # Time Complexity: O(nlog(n)log(M))
        # Space Complexity: O(n)

        assert self.longestSubsequence([5, 4, 7]) == 2
        assert self.longestSubsequence([2, 3, 6]) == 3
        assert self.longestSubsequence([0, 1]) == 1
