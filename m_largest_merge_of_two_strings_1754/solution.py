# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1754.Largest%20Merge%20Of%20Two%20Strings


class Solution:
    def largestMerge(self, word1: str, word2: str) -> str:
        i = j = 0
        ans = []
        while i < len(word1) and j < len(word2):
            if word1[i:] > word2[j:]:
                ans.append(word1[i])
                i += 1
            else:
                ans.append(word2[j])
                j += 1
        ans.append(word1[i:])
        ans.append(word2[j:])
        return "".join(ans)

    def run(self):
        # Time Complexity: O((m+n)^2)
        # Space Complexity: O(m+n)

        assert self.largestMerge('cabaa', 'bcaaa') == 'cbcabaaaaa'
        assert self.largestMerge('abcabc', 'abdcaba') == 'abdcabcabcaba'
