# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3186.Maximum%20Total%20Damage%20With%20Spell%20Casting
from collections import Counter
from functools import cache
from bisect import bisect_right


class Solution:
    def maximumTotalDamage(self, power: list[int]) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= n:
                return 0
            a = dfs(i + cnt[power[i]])
            b = power[i] * cnt[power[i]] + dfs(nxt[i])
            return max(a, b)

        n = len(power)
        cnt = Counter(power)
        power.sort()
        nxt = [bisect_right(power, x + 2, lo=i + 1) for i, x in enumerate(power)]
        return dfs(0)

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maximumTotalDamage([1, 1, 3, 4]) == 6
        assert self.maximumTotalDamage([7, 1, 6, 6]) == 13
