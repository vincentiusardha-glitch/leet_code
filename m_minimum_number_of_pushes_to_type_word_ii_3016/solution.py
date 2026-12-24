# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3016.Minimum%20Number%20of%20Pushes%20to%20Type%20Word%20II
from collections import Counter


class Solution:
    def minimumPushes(self, word: str) -> int:
        cnt = Counter(word)
        ans = 0
        for i, x in enumerate(sorted(cnt.values(), reverse=True)):
            ans += (i // 8 + 1) * x
        return ans

    def run(self):
        # Time Complexity: O(n+|Sigma|log|Sigma|)
        # Space Complexity: O(|Sigma|)

        assert self.minimumPushes('abcde') == 5
        assert self.minimumPushes('xyzxyzxyzxyz') == 12
        assert self.minimumPushes('aabbccddeeffgghhiiiiii') == 24
