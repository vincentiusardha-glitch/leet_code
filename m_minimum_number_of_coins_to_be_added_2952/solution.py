# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2952.Minimum%20Number%20of%20Coins%20to%20be%20Added


class Solution:
    def minimumAddedCoins(self, coins: list[int], target: int) -> int:
        coins.sort()
        s = 1
        ans = i = 0
        while s <= target:
            if i < len(coins) and coins[i] <= s:
                s += coins[i]
                i += 1
            else:
                s <<= 1
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.minimumAddedCoins([1, 4, 10], 19) == 2
        assert self.minimumAddedCoins([1, 4, 10, 5, 7, 19], 19) == 1
        assert self.minimumAddedCoins([1, 1, 1], 20) == 3
