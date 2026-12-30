# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3137.Minimum%20Number%20of%20Operations%20to%20Make%20Word%20K-Periodic
from collections import Counter


class Solution:
    def minimumOperationsToMakeKPeriodic(self, word: str, k: int) -> int:
        n = len(word)
        return n // k - max(Counter(word[i : i + k] for i in range(0, n, k)).values())

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumOperationsToMakeKPeriodic('leetcodeleet', 4) == 1
        assert self.minimumOperationsToMakeKPeriodic('leetcoleet', 2) == 3
