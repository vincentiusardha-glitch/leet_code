# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2546.Apply%20Bitwise%20Operations%20to%20Make%20Strings%20Equal


class Solution:
    def makeStringsEqual(self, s: str, target: str) -> bool:
        return ("1" in s) == ("1" in target)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.makeStringsEqual('1010', '0110') == True
        assert self.makeStringsEqual('11', '00') == False
