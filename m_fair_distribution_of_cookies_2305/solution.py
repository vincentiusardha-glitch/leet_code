# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2305.Fair%20Distribution%20of%20Cookies
from math import inf


class Solution:
    def distributeCookies(self, cookies: list[int], k: int) -> int:
        def dfs(i):
            if i >= len(cookies):
                nonlocal ans
                ans = max(cnt)
                return
            for j in range(k):
                if cnt[j] + cookies[i] >= ans or (j and cnt[j] == cnt[j - 1]):
                    continue
                cnt[j] += cookies[i]
                dfs(i + 1)
                cnt[j] -= cookies[i]

        ans = inf
        cnt = [0] * k
        cookies.sort(reverse=True)
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(k^(n+1))
        # Space Complexity: O(k+n)

        assert self.distributeCookies([8, 15, 10, 20, 8], 2) == 31
        assert self.distributeCookies([6, 1, 3, 2, 2, 4, 1, 2], 3) == 7
