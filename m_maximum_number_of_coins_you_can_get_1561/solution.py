# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1561.Maximum%20Number%20of%20Coins%20You%20Can%20Get


class Solution:
    def maxCoins(self, piles: list[int]) -> int:
        piles.sort()
        return sum(piles[len(piles) // 3 :][::2])

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.maxCoins([2, 4, 1, 2, 7, 8]) == 9
        assert self.maxCoins([2, 4, 5]) == 4
        assert self.maxCoins([9, 8, 7, 6, 5, 1, 2, 3, 4]) == 18
