# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3365.Rearrange%20K%20Substrings%20to%20Form%20Target%20String
from collections import Counter


class Solution:
    def isPossibleToRearrange(self, s: str, t: str, k: int) -> bool:
        cnt = Counter()
        n = len(s)
        m = n // k
        for i in range(0, n, m):
            cnt[s[i : i + m]] += 1
            cnt[t[i : i + m]] -= 1
        return all(v == 0 for v in cnt.values())

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.isPossibleToRearrange('abcd', 'cdab', 2) == True
        assert self.isPossibleToRearrange('aabbcc', 'bbaacc', 3) == True
        assert self.isPossibleToRearrange('aabbcc', 'bbaacc', 2) == False
