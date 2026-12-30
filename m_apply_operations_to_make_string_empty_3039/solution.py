# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3039.Apply%20Operations%20to%20Make%20String%20Empty
from collections import Counter


class Solution:
    def lastNonEmptyString(self, s: str) -> str:
        cnt = Counter(s)
        mx = cnt.most_common(1)[0][1]
        last = {c: i for i, c in enumerate(s)}
        return "".join(c for i, c in enumerate(s) if cnt[c] == mx and last[c] == i)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(|Sigma|)

        assert self.lastNonEmptyString('aabcbbca') == 'ba'
        assert self.lastNonEmptyString('abcd') == 'abcd'
