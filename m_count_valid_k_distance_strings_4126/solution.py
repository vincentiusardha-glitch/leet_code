# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4126.Count%20Valid%20K-Distance%20Strings


class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        mod = 10**9 + 7
        return pow(26, k, mod) * pow(25, n - k, mod) % mod

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.countValidStrings(3, 1) == 16250
        assert self.countValidStrings(3, 2) == 16900
