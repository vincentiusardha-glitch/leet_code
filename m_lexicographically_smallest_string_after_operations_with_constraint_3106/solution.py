# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3106.Lexicographically%20Smallest%20String%20After%20Operations%20With%20Constraint
from string import ascii_lowercase


class Solution:
    def getSmallestString(self, s: str, k: int) -> str:
        cs = list(s)
        for i, c1 in enumerate(s):
            for c2 in ascii_lowercase:
                if c2 >= c1:
                    break
                d = min(ord(c1) - ord(c2), 26 - ord(c1) + ord(c2))
                if d <= k:
                    cs[i] = c2
                    k -= d
                    break
        return "".join(cs)

    def run(self):
        # Time Complexity: O(n|Sigma|)
        # Space Complexity: O(n)

        assert self.getSmallestString('zbbz', 3) == 'aaaz'
        assert self.getSmallestString('xaxcd', 4) == 'aawcd'
        assert self.getSmallestString('lol', 0) == 'lol'
