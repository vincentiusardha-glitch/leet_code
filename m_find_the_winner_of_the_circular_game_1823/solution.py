# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1823.Find%20the%20Winner%20of%20the%20Circular%20Game


class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        if n == 1:
            return 1
        ans = (k + self.findTheWinner(n - 1, k)) % n
        return n if ans == 0 else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findTheWinner(5, 2) == 3
        assert self.findTheWinner(6, 5) == 1
