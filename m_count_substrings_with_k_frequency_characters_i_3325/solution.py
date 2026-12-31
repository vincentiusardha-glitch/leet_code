# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3325.Count%20Substrings%20With%20K-Frequency%20Characters%20I
from collections import Counter


class Solution:
    def numberOfSubstrings(self, s: str, k: int) -> int:
        cnt = Counter()
        ans = l = 0
        for c in s:
            cnt[c] += 1
            while cnt[c] >= k:
                cnt[s[l]] -= 1
                l += 1
            ans += l
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(|Sigma|)

        assert self.numberOfSubstrings('abacb', 2) == 4
        assert self.numberOfSubstrings('abcde', 1) == 15
