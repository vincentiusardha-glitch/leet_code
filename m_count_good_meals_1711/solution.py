# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1711.Count%20Good%20Meals
from collections import Counter


class Solution:
    def countPairs(self, deliciousness: list[int]) -> int:
        mod = 10**9 + 7
        mx = max(deliciousness) << 1
        cnt = Counter()
        ans = 0
        for d in deliciousness:
            s = 1
            while s <= mx:
                ans = (ans + cnt[s - d]) % mod
                s <<= 1
            cnt[d] += 1
        return ans

    def run(self):
        # Time Complexity: O(n * log(M + 2))
        # Space Complexity: O(n)

        assert self.countPairs([1, 3, 5, 7, 9]) == 4
        assert self.countPairs([1, 1, 1, 3, 3, 3, 7]) == 15
