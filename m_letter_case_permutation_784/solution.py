# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0784.Letter%20Case%20Permutation


class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        def dfs(i: int) -> None:
            if i >= len(t):
                ans.append("".join(t))
                return
            dfs(i + 1)
            if t[i].isalpha():
                t[i] = chr(ord(t[i]) ^ 32)
                dfs(i + 1)

        t = list(s)
        ans = []
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(n*2^n)

        assert sorted(self.letterCasePermutation('a1b2')) == sorted(['a1b2', 'a1B2', 'A1b2', 'A1B2'])
        assert sorted(self.letterCasePermutation('3z4')) == sorted(['3z4', '3Z4'])
