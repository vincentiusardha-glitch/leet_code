# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1202.Smallest%20String%20With%20Swaps
from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        def find(x: int) -> int:
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        n = len(s)
        p = list(range(n))
        for a, b in pairs:
            p[find(a)] = find(b)
        d = defaultdict(list)
        for i, c in enumerate(s):
            d[find(i)].append(c)
        for i in d.keys():
            d[i].sort(reverse=True)
        return "".join(d[find(i)].pop() for i in range(n))

    def run(self):
        # Time Complexity: O((n+m)*log(n))
        # Space Complexity: O(n)

        assert self.smallestStringWithSwaps('dcab', [[0, 3], [1, 2]]) == 'bacd'
        assert self.smallestStringWithSwaps('dcab', [[0, 3], [1, 2], [0, 2]]) == 'abcd'
        assert self.smallestStringWithSwaps('cba', [[0, 1], [1, 2]]) == 'abc'
