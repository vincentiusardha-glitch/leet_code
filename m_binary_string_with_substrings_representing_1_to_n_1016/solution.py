# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1016.Binary%20String%20With%20Substrings%20Representing%201%20To%20N


class Solution:
    def queryString(self, s: str, n: int) -> bool:
        if n > 1000:
            return False
        return all(bin(i)[2:] in s for i in range(n, n // 2, -1))

    def run(self):
        # Time Complexity: O(n*m*log(n+1))
        # Space Complexity: O(log(n+1))

        assert self.queryString('0110', 3) == True
        assert self.queryString('0110', 4) == False
