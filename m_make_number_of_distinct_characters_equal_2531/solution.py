# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2531.Make%20Number%20of%20Distinct%20Characters%20Equal
from collections import Counter


class Solution:
    def isItPossible(self, word1: str, word2: str) -> bool:
        cnt1 = Counter(word1)
        cnt2 = Counter(word2)
        x, y = len(cnt1), len(cnt2)
        for c1, v1 in cnt1.items():
            for c2, v2 in cnt2.items():
                if c1 == c2:
                    if x == y:
                        return True
                else:
                    a = x - (v1 == 1) + (cnt1[c2] == 0)
                    b = y - (v2 == 1) + (cnt2[c1] == 0)
                    if a == b:
                        return True
        return False

    def run(self):
        # Time Complexity: O(n+m+26^2)
        # Space Complexity: O(26)

        assert self.isItPossible('ac', 'b') == False
        assert self.isItPossible('abcc', 'aab') == True
        assert self.isItPossible('abcde', 'fghij') == True
