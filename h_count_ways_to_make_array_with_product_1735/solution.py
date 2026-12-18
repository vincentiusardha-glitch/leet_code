# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1735.Count%20Ways%20to%20Make%20Array%20With%20Product
from collections import defaultdict

N = 10020
MOD = 10**9 + 7
f = [1] * N
g = [1] * N
p = defaultdict(list)
for i in range(1, N):
    f[i] = f[i - 1] * i % MOD
    g[i] = pow(f[i], MOD - 2, MOD)
    x = i
    j = 2
    while j <= x // j:
        if x % j == 0:
            cnt = 0
            while x % j == 0:
                cnt += 1
                x //= j
            p[i].append(cnt)
        j += 1
    if x > 1:
        p[i].append(1)


def comb(n, k):
    return f[n] * g[k] * g[n - k] % MOD


class Solution:
    def waysToFillArray(self, queries: list[list[int]]) -> list[int]:
        ans = []
        for n, k in queries:
            t = 1
            for x in p[k]:
                t = t * comb(x + n - 1, n - 1) % MOD
            ans.append(t)
        return ans

    def run(self):
        # Time Complexity: O(q*n)
        # Space Complexity: O(q+n)

        assert self.waysToFillArray([[2, 6], [5, 1], [73, 660]]) == [4, 1, 50734910]
        assert self.waysToFillArray([[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]) == [
            1,
            2,
            3,
            10,
            5,
        ]
