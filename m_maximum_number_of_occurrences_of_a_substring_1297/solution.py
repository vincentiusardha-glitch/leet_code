# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1297.Maximum%20Number%20of%20Occurrences%20of%20a%20Substring
from collections import Counter


class Solution:
    def maxFreq(self, s: str, maxLetters: int, minSize: int, maxSize: int) -> int:
        ans = 0
        cnt = Counter()
        for i in range(len(s) - minSize + 1):
            t = s[i : i + minSize]
            ss = set(t)
            if len(ss) <= maxLetters:
                cnt[t] += 1
                ans = max(ans, cnt[t])
        return ans

    def run(self):
        # Time Complexity: O(n*k)
        # Space Complexity: O(n*k)

        assert self.maxFreq('aababcaab', 2, 3, 4) == 2
        assert self.maxFreq('aaaa', 1, 3, 3) == 2
