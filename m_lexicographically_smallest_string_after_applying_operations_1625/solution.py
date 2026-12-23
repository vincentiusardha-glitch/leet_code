# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1625.Lexicographically%20Smallest%20String%20After%20Applying%20Operations
from collections import deque


class Solution:
    def findLexSmallestString(self, s: str, a: int, b: int) -> str:
        q = deque([s])
        vis = {s}
        ans = s
        while q:
            s = q.popleft()
            if ans > s:
                ans = s
            t1 = ''.join(
                [str((int(c) + a) % 10) if i & 1 else c for i, c in enumerate(s)]
            )
            t2 = s[-b:] + s[:-b]
            for t in (t1, t2):
                if t not in vis:
                    vis.add(t)
                    q.append(t)
        return ans

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^3)

        assert self.findLexSmallestString('5525', 9, 2) == '2050'
        assert self.findLexSmallestString('74', 5, 1) == '24'
        assert self.findLexSmallestString('0011', 4, 2) == '0011'
