# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1915.Number%20of%20Wonderful%20Substrings
from collections import defaultdict


class Solution:
    def wonderfulSubstrings(self, word: str) -> int:
        cnt = defaultdict(int)
        cnt[0] = 1
        ans = st = 0
        for c in word:
            st ^= 1 << (ord(c) - ord("a"))
            ans += cnt[st]
            ans += sum(cnt[st ^ (1 << i)] for i in range(10))
            cnt[st] += 1
        return ans

    def run(self):
        # Time Complexity: O(nSigma)
        # Space Complexity: O(2^{Sigma})

        assert self.wonderfulSubstrings('aba') == 4
        assert self.wonderfulSubstrings('aabb') == 9
        assert self.wonderfulSubstrings('he') == 2
