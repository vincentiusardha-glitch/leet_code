# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1616.Split%20Two%20Strings%20to%20Make%20Palindrome


class Solution:
    def checkPalindromeFormation(self, a: str, b: str) -> bool:
        def check1(a: str, b: str) -> bool:
            i, j = 0, len(b) - 1
            while i < j and a[i] == b[j]:
                i, j = i + 1, j - 1
            return i >= j or check2(a, i, j) or check2(b, i, j)

        def check2(a: str, i: int, j: int) -> bool:
            return a[i : j + 1] == a[i : j + 1][::-1]

        return check1(a, b) or check1(b, a)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.checkPalindromeFormation('x', 'y') == True
        assert self.checkPalindromeFormation('xbdef', 'xecab') == False
        assert self.checkPalindromeFormation('ulacfd', 'jizalu') == True
