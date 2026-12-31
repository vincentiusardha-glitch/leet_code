# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4050.Minimum%20Days%20to%20Score%20Exactly%20N%20Points
from math import inf


mx = 10**5 + 1
f = [inf] * mx
f[0] = -1
for i in range(1, mx):
    j = 1
    while (s := (1 + j) * j // 2) <= i:
        f[i] = min(f[i], f[i - s] + j + 1)
        j += 1


class Solution:
    def minDays(self, n: int) -> int:
        return f[n]

    def run(self):
        # Time Complexity: O(M·sqrt(M))
        # Space Complexity: O(M)

        assert self.minDays(2) == 3
        assert self.minDays(9) == 6
        assert self.minDays(12) == 7
