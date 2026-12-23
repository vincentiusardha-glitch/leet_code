# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2131.Longest%20Palindrome%20by%20Concatenating%20Two%20Letter%20Words
from collections import Counter


class Solution:
    def longestPalindrome(self, words: list[str]) -> int:
        cnt = Counter(words)
        ans = x = 0
        for k, v in cnt.items():
            if k[0] == k[1]:
                x += v & 1
                ans += v // 2 * 2 * 2
            else:
                ans += min(v, cnt[k[::-1]]) * 2
        ans += 2 if x else 0
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.longestPalindrome(['lc', 'cl', 'gg']) == 6
        assert self.longestPalindrome(['ab', 'ty', 'yt', 'lc', 'cl', 'ab']) == 8
        assert self.longestPalindrome(['cc', 'll', 'xx']) == 2
