# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3839.Number%20of%20Prefix%20Connected%20Groups
from collections import Counter


class Solution:
    def prefixConnected(self, words: list[str], k: int) -> int:
        cnt = Counter()
        for w in words:
            if len(w) >= k:
                cnt[w[:k]] += 1
        return sum(v > 1 for v in cnt.values())

    def run(self):
        # Time Complexity: O(n*k)
        # Space Complexity: O(n*k)

        assert self.prefixConnected(['apple', 'apply', 'banana', 'bandit'], 2) == 2
        assert self.prefixConnected(['car', 'cat', 'cartoon'], 3) == 1
        assert self.prefixConnected(['bat', 'dog', 'dog', 'doggy', 'bat'], 3) == 2
