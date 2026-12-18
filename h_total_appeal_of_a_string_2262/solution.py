# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2262.Total%20Appeal%20of%20A%20String


class Solution:
    def appealSum(self, s: str) -> int:
        ans = t = 0
        pos = [-1] * 26
        for i, c in enumerate(s):
            c = ord(c) - ord("a")
            t += i - pos[c]
            ans += t
            pos[c] = i
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(26)

        assert self.appealSum("abbca") == 28
        assert self.appealSum("code") == 20
