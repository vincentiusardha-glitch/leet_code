# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1657.Determine%20if%20Two%20Strings%20Are%20Close
from collections import Counter


class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        cnt1, cnt2 = Counter(word1), Counter(word2)
        return sorted(cnt1.values()) == sorted(cnt2.values()) and set(
            cnt1.keys()
        ) == set(cnt2.keys())

    def run(self):
        # Time Complexity: O(m+n+ClogC)
        # Space Complexity: O(C)

        assert self.closeStrings('abc', 'bca') == True
        assert self.closeStrings('a', 'aa') == False
        assert self.closeStrings('cabbba', 'abbccc') == True
