# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2109.Adding%20Spaces%20to%20a%20String


class Solution:
    def addSpaces(self, s: str, spaces: list[int]) -> str:
        ans = []
        j = 0
        for i, c in enumerate(s):
            if j < len(spaces) and i == spaces[j]:
                ans.append(' ')
                j += 1
            ans.append(c)
        return ''.join(ans)

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(n+m)

        assert self.addSpaces('LeetcodeHelpsMeLearn', [8, 13, 15]) == 'Leetcode Helps Me Learn'
        assert self.addSpaces('icodeinpython', [1, 5, 7, 9]) == 'i code in py thon'
        assert self.addSpaces('spacing', [0, 1, 2, 3, 4, 5, 6]) == ' s p a c i n g'
