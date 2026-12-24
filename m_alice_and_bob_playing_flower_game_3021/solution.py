# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3021.Alice%20and%20Bob%20Playing%20Flower%20Game


class Solution:
    def flowerGame(self, n: int, m: int) -> int:
        a1 = (n + 1) // 2
        b1 = (m + 1) // 2
        a2 = n // 2
        b2 = m // 2
        return a1 * b2 + a2 * b1

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.flowerGame(3, 2) == 3
        assert self.flowerGame(1, 1) == 0
