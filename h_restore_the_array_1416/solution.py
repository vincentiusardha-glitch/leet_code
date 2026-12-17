# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1416.Restore%20The%20Array


class Solution:
    def numberOfArrays(self, s: str, k: int) -> int:
        mod = 10**9 + 7
        n = len(s)
        f = [0] * (n + 1)
        f[n] = 1
        for i in range(n - 1, -1, -1):
            if s[i] == "0":
                continue
            x = 0
            for j in range(i, n):
                x = x * 10 + int(s[j])
                if x > k:
                    break
                f[i] = (f[i] + f[j + 1]) % mod
        return f[0]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.numberOfArrays("1000", 10000) == 1
        assert self.numberOfArrays("1000", 10) == 0
        assert self.numberOfArrays("1317", 2000) == 8
