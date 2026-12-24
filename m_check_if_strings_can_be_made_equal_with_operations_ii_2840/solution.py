# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2840.Check%20if%20Strings%20Can%20be%20Made%20Equal%20With%20Operations%20II
from collections import Counter


class Solution:
    def checkStrings(self, s1: str, s2: str) -> bool:
        return Counter(s1[::2]) == Counter(s2[::2]) and Counter(s1[1::2]) == Counter(
            s2[1::2]
        )

    def run(self):
        # Time Complexity: O(n+|Sigma|)
        # Space Complexity: O(|Sigma|)

        assert self.checkStrings('abcdba', 'cabdab') == True
        assert self.checkStrings('abe', 'bea') == False
