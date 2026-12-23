# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1461.Check%20If%20a%20String%20Contains%20All%20Binary%20Codes%20of%20Size%20K


class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        n = len(s)
        m = 1 << k
        if n - k + 1 < m:
            return False
        ss = {s[i : i + k] for i in range(n - k + 1)}
        return len(ss) == m

    def run(self):
        # Time Complexity: O(nk)
        # Space Complexity: O(n)

        assert self.hasAllCodes('00110110', 2) == True
        assert self.hasAllCodes('0110', 1) == True
        assert self.hasAllCodes('0110', 2) == False
