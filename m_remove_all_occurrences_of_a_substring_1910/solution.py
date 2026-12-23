# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1910.Remove%20All%20Occurrences%20of%20a%20Substring


class Solution:
    def removeOccurrences(self, s: str, part: str) -> str:
        while part in s:
            s = s.replace(part, '', 1)
        return s

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.removeOccurrences('daabcbaabcbc', 'abc') == 'dab'
        assert self.removeOccurrences('axxxxyyyyb', 'xy') == 'ab'
