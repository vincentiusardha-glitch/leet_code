# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1723.Find%20Minimum%20Time%20to%20Finish%20All%20Jobs
from math import inf


class Solution:
    def minimumTimeRequired(self, jobs: list[int], k: int) -> int:
        def dfs(i):
            nonlocal ans
            if i == len(jobs):
                ans = min(ans, max(cnt))
                return
            for j in range(k):
                if cnt[j] + jobs[i] >= ans:
                    continue
                cnt[j] += jobs[i]
                dfs(i + 1)
                cnt[j] -= jobs[i]
                if cnt[j] == 0:
                    break

        cnt = [0] * k
        jobs.sort(reverse=True)
        ans = inf
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(k*3^n)
        # Space Complexity: O(2^n)

        assert self.minimumTimeRequired([3, 2, 3], 3) == 3
        assert self.minimumTimeRequired([1, 2, 4, 7, 8], 2) == 11
