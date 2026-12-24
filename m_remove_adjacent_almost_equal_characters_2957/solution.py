# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2957.Remove%20Adjacent%20Almost-Equal%20Characters


class Solution:
    def removeAlmostEqualCharacters(self, word: str) -> int:
        ans = 0
        i, n = 1, len(word)
        while i < n:
            if abs(ord(word[i]) - ord(word[i - 1])) < 2:
                ans += 1
                i += 2
            else:
                i += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.removeAlmostEqualCharacters('aaaaa') == 2
        assert self.removeAlmostEqualCharacters('abddez') == 2
        assert self.removeAlmostEqualCharacters('zyxyxyz') == 3
