# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0524.Longest%20Word%20in%20Dictionary%20through%20Deleting


class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        def check(s: str, t: str) -> bool:
            m, n = len(s), len(t)
            i = j = 0
            while i < m and j < n:
                if s[i] == t[j]:
                    i += 1
                j += 1
            return i == m

        ans = ""
        for t in dictionary:
            if check(t, s) and (len(ans) < len(t) or (len(ans) == len(t) and ans > t)):
                ans = t
        return ans

    def run(self):
        # Time Complexity: O(dictionary_chars+n*d)
        # Space Complexity: O(d)

        assert self.findLongestWord('abpcplea', ['ale', 'apple', 'monkey', 'plea']) == 'apple'
        assert self.findLongestWord('abpcplea', ['a', 'b', 'c']) == 'a'
