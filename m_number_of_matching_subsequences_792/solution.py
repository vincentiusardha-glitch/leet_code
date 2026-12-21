# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0792.Number%20of%20Matching%20Subsequences
from collections import defaultdict, deque


class Solution:
    def numMatchingSubseq(self, s: str, words: list[str]) -> int:
        d = defaultdict(deque)
        for w in words:
            d[w[0]].append(w)
        ans = 0
        for c in s:
            for _ in range(len(d[c])):
                t = d[c].popleft()
                if len(t) == 1:
                    ans += 1
                else:
                    d[t[1]].append(t[1:])
        return ans

    def run(self):
        # Time Complexity: O(n+L)
        # Space Complexity: O(L)

        assert self.numMatchingSubseq('abcde', ['a', 'bb', 'acd', 'ace']) == 3
        assert self.numMatchingSubseq('dsahjpjauf', ['ahjpjau', 'ja', 'ahbwzgqnuk', 'tnmlanowax']) == 2
