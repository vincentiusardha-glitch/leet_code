# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0012.Integer%20to%20Roman


class Solution:
    def intToRoman(self, num: int) -> str:
        cs = ('M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I')
        vs = (1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1)
        ans = []
        for c, v in zip(cs, vs):
            while num >= v:
                num -= v
                ans.append(c)
        return ''.join(ans)

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.intToRoman(3749) == 'MMMDCCXLIX'
        assert self.intToRoman(58) == 'LVIII'
        assert self.intToRoman(1994) == 'MCMXCIV'
