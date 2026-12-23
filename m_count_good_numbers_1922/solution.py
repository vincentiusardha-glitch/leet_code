# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1922.Count%20Good%20Numbers


class Solution:
    def countGoodNumbers(self, n: int) -> int:
        mod = 10**9 + 7
        return pow(5, (n + 1) >> 1, mod) * pow(4, n >> 1, mod) % mod

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.countGoodNumbers(1) == 5
        assert self.countGoodNumbers(4) == 400
        assert self.countGoodNumbers(50) == 564908303
