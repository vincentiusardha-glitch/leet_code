# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3881.Direction%20Assignments%20with%20Exactly%20K%20Visible%20People


N = 100001
MOD = 10**9 + 7
f = [1] * N
g = [1] * N
for i in range(1, N):
    f[i] = f[i - 1] * i % MOD
    g[i] = pow(f[i], MOD - 2, MOD)


def comb(n, k):
    return f[n] * g[k] * g[n - k] % MOD


class Solution:
    def countVisiblePeople(self, n: int, pos: int, k: int) -> int:
        l, r = pos, n - pos - 1
        ans = 0
        for a in range(min(k, l) + 1):
            b = k - a
            if b <= r:
                ans += 2 * comb(l, a) * comb(r, b)
                ans %= MOD
        return ans

    def run(self):
        # Time Complexity: O(n·log(MOD))
        # Space Complexity: O(n)

        assert self.countVisiblePeople(3, 1, 0) == 2
        assert self.countVisiblePeople(3, 2, 1) == 4
        assert self.countVisiblePeople(1, 0, 0) == 2
