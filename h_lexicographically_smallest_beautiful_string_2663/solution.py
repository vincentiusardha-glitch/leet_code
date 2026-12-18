# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2663.Lexicographically%20Smallest%20Beautiful%20String


class Solution:
    def smallestBeautifulString(self, s: str, k: int) -> str:
        n = len(s)
        cs = list(s)
        for i in range(n - 1, -1, -1):
            p = ord(cs[i]) - ord("a") + 1
            for j in range(p, k):
                c = chr(ord("a") + j)
                if (i > 0 and cs[i - 1] == c) or (i > 1 and cs[i - 2] == c):
                    continue
                cs[i] = c
                for l in range(i + 1, n):
                    for m in range(k):
                        c = chr(ord("a") + m)
                        if (l > 0 and cs[l - 1] == c) or (l > 1 and cs[l - 2] == c):
                            continue
                        cs[l] = c
                        break
                return "".join(cs)
        return ""

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.smallestBeautifulString("abcz", 26) == "abda"
        assert self.smallestBeautifulString("dc", 4) == ""
