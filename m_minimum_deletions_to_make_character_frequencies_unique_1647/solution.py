# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1647.Minimum%20Deletions%20to%20Make%20Character%20Frequencies%20Unique
from math import inf
from collections import Counter


class Solution:
    def minDeletions(self, s: str) -> int:
        cnt = Counter(s)
        ans, pre = 0, inf
        for v in sorted(cnt.values(), reverse=True):
            if pre == 0:
                ans += v
            elif v >= pre:
                ans += v - pre + 1
                pre -= 1
            else:
                pre = v
        return ans

    def run(self):
        # Time Complexity: O(n+|Sigma|log|Sigma|)
        # Space Complexity: O(|Sigma|)

        assert self.minDeletions('aab') == 0
        assert self.minDeletions('aaabbbcc') == 2
        assert self.minDeletions('ceabaacb') == 2
