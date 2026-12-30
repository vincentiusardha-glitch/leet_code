# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3612.Process%20String%20with%20Special%20Operations%20I


class Solution:
    def processStr(self, s: str) -> str:
        result = []
        for c in s:
            if c.isalpha():
                result.append(c)
            elif c == "*" and result:
                result.pop()
            elif c == "#":
                result.extend(result)
            elif c == "%":
                result.reverse()
        return "".join(result)

    def run(self):
        # Time Complexity: O(2^n)
        # Space Complexity: O(1)

        assert self.processStr('a#b%*') == 'ba'
        assert self.processStr('z*#') == ''
