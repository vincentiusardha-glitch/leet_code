# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0722.Remove%20Comments


class Solution:
    def removeComments(self, source: list[str]) -> list[str]:
        ans = []
        t = []
        block_comment = False
        for s in source:
            i, m = 0, len(s)
            while i < m:
                if block_comment:
                    if i + 1 < m and s[i : i + 2] == "*/":
                        block_comment = False
                        i += 1
                else:
                    if i + 1 < m and s[i : i + 2] == "/*":
                        block_comment = True
                        i += 1
                    elif i + 1 < m and s[i : i + 2] == "//":
                        break
                    else:
                        t.append(s[i])
                i += 1
            if not block_comment and t:
                ans.append("".join(t))
                t.clear()
        return ans

    def run(self):
        # Time Complexity: O(L)
        # Space Complexity: O(L)

        assert self.removeComments(["a/*comment","line","more_comment*/b"]) == ["ab"]
        assert self.removeComments(["a//x", "//y", "b"]) == ["a","b"]
