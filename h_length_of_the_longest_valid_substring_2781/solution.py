# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2781.Length%20of%20the%20Longest%20Valid%20Substring


class Solution:
    def longestValidSubstring(self, word: str, forbidden: list[str]) -> int:
        s = set(forbidden)
        ans = i = 0
        for j in range(len(word)):
            for k in range(j, max(j - 10, i - 1), -1):
                if word[k : j + 1] in s:
                    i = k + 1
                    break
            ans = max(ans, j - i + 1)
        return ans

    def run(self):
        # Time Complexity: O(n*L^2)
        # Space Complexity: O(n*L)

        assert self.longestValidSubstring("cbaaaabc", ["aaa", "cb"]) == 4
        assert self.longestValidSubstring("leetcode", ["de", "le", "e"]) == 4
