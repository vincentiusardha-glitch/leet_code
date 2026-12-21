# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0756.Pyramid%20Transition%20Matrix
from collections import defaultdict
from functools import cache
from itertools import pairwise, product


class Solution:
    def pyramidTransition(self, bottom: str, allowed: list[str]) -> bool:
        @cache
        def dfs(s: str) -> bool:
            if len(s) == 1:
                return True
            t = []
            for a, b in pairwise(s):
                cs = d[a, b]
                if not cs:
                    return False
                t.append(cs)
            return any(dfs("".join(nxt)) for nxt in product(*t))

        d = defaultdict(list)
        for a, b, c in allowed:
            d[a, b].append(c)
        return dfs(bottom)

    def run(self):
        # Time Complexity: O(6^(n*n))
        # Space Complexity: O(6^(n*n))

        assert self.pyramidTransition('BCD', ['BCC', 'CDE', 'CEA', 'FFF']) == True
        assert self.pyramidTransition('AAAA', ['AAB', 'AAC', 'BCD', 'BBE', 'DEF']) == False
