# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3085.Minimum%20Deletions%20to%20Make%20String%20K-Special
from collections import Counter


class Solution:
    def minimumDeletions(self, word: str, k: int) -> int:
        def f(v: int) -> int:
            ans = 0
            for x in nums:
                if x < v:
                    ans += x
                elif x > v + k:
                    ans += x - v - k
            return ans

        nums = Counter(word).values()
        return min(f(v) for v in range(len(word) + 1))

    def run(self):
        # Time Complexity: O(n|Sigma|)
        # Space Complexity: O(|Sigma|)

        assert self.minimumDeletions('aabcaba', 0) == 3
        assert self.minimumDeletions('dabdcbdcdcd', 2) == 2
        assert self.minimumDeletions('aaabaaa', 2) == 1
