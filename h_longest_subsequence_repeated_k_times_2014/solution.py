# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2014.Longest%20Subsequence%20Repeated%20k%20Times
from string import ascii_lowercase
from collections import Counter, deque


class Solution:
    def longestSubsequenceRepeatedK(self, s: str, k: int) -> str:
        def check(t: str, k: int) -> bool:
            i = 0
            for c in s:
                if c == t[i]:
                    i += 1
                    if i == len(t):
                        k -= 1
                        if k == 0:
                            return True
                        i = 0
            return False

        cnt = Counter(s)
        cs = [c for c in ascii_lowercase if cnt[c] >= k]
        q = deque([""])
        ans = ""
        while q:
            cur = q.popleft()
            for c in cs:
                nxt = cur + c
                if check(nxt, k):
                    ans = nxt
                    q.append(nxt)
        return ans

    def run(self):
        # Time Complexity: O(n*7!)
        # Space Complexity: O(n)

        assert self.longestSubsequenceRepeatedK("letsleetcode", 2) == "let"
        assert self.longestSubsequenceRepeatedK("bb", 2) == "b"
        assert self.longestSubsequenceRepeatedK("ab", 2) == ""
