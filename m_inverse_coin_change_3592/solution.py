# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3592.Inverse%20Coin%20Change


class Solution:
    def findCoins(self, numWays: list[int]) -> list[int]:
        ways = [1] + [0] * len(numWays)
        coins = []
        for i, target in enumerate(numWays, 1):
            if ways[i] == target:
                continue
            if ways[i] + 1 != target:
                return []
            coins.append(i)
            for j in range(i, len(ways)):
                ways[j] += ways[j - i]
        return coins

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.findCoins([0, 1, 0, 2, 0, 3, 0, 4, 0, 5]) == [2, 4, 6]
        assert self.findCoins([1, 2, 2, 3, 4]) == [1, 2, 5]
        assert self.findCoins([1, 2, 3, 4, 15]) == []
