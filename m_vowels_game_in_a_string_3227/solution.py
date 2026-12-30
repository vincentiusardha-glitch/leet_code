# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3227.Vowels%20Game%20in%20a%20String


class Solution:
    def doesAliceWin(self, s: str) -> bool:
        vowels = set("aeiou")
        return any(c in vowels for c in s)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.doesAliceWin('leetcoder') == True
        assert self.doesAliceWin('bbcd') == False
