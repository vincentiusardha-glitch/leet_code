# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3863.Minimum%20Operations%20to%20Sort%20a%20String
from itertools import pairwise


class Solution:
    def minOperations(self, s: str) -> int:
        if all(a <= b for a, b in pairwise(s)):
            return 0
        if len(s) == 2:
            return -1
        mn, mx = min(s), max(s)
        if s[0] == mn or s[-1] == mx:
            return 1
        if any(c in [mn, mx] for c in s[1:-1]):
            return 2
        return 3

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minOperations('dog') == 1
        assert self.minOperations('card') == 2
        assert self.minOperations('gf') == -1
