# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1400.Construct%20K%20Palindrome%20Strings
from collections import Counter


class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if len(s) < k:
            return False
        cnt = Counter(s)
        return sum(v & 1 for v in cnt.values()) <= k

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.canConstruct('annabelle', 2) == True
        assert self.canConstruct('leetcode', 3) == False
        assert self.canConstruct('True', 4) == True
