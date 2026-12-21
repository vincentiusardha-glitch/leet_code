# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1191.K-Concatenation%20Maximum%20Sum


class Solution:
    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:
        s = mx_pre = mi_pre = mx_sub = 0
        for x in arr:
            s += x
            mx_pre = max(mx_pre, s)
            mi_pre = min(mi_pre, s)
            mx_sub = max(mx_sub, s - mi_pre)
        ans = mx_sub
        mod = 10**9 + 7
        if k == 1:
            return ans % mod
        mx_suf = s - mi_pre
        ans = max(ans, mx_pre + mx_suf)
        if s > 0:
            ans = max(ans, (k - 2) * s + mx_pre + mx_suf)
        return ans % mod

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.kConcatenationMaxSum([1, 2], 3) == 9
        assert self.kConcatenationMaxSum([1, -2, 1], 5) == 2
        assert self.kConcatenationMaxSum([-1, -2], 7) == 0
