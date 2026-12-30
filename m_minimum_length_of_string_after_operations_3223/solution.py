# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3223.Minimum%20Length%20of%20String%20After%20Operations
from collections import Counter


class Solution:
    def minimumLength(self, s: str) -> int:
        cnt = Counter(s)
        return sum(1 if x & 1 else 2 for x in cnt.values())

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(|Sigma|)

        assert self.minimumLength('abaacbcbb') == 5
        assert self.minimumLength('aa') == 2
