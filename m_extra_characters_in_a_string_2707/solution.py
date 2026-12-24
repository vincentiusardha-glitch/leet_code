# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2707.Extra%20Characters%20in%20a%20String


class Solution:
    def minExtraChar(self, s: str, dictionary: list[str]) -> int:
        ss = set(dictionary)
        n = len(s)
        f = [0] * (n + 1)
        for i in range(1, n + 1):
            f[i] = f[i - 1] + 1
            for j in range(i):
                if s[j:i] in ss and f[j] < f[i]:
                    f[i] = f[j]
        return f[n]

    def run(self):
        # Time Complexity: O(n^3+L)
        # Space Complexity: O(n+L)

        assert self.minExtraChar('leetscode', ['leet', 'code', 'leetcode']) == 1
        assert self.minExtraChar('sayhelloworld', ['hello', 'world']) == 3
