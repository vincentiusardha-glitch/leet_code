# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3259.Maximum%20Energy%20Boost%20From%20Two%20Drinks


class Solution:
    def maxEnergyBoost(self, energyDrinkA: list[int], energyDrinkB: list[int]) -> int:
        n = len(energyDrinkA)
        f = [[0] * 2 for _ in range(n)]
        f[0][0] = energyDrinkA[0]
        f[0][1] = energyDrinkB[0]
        for i in range(1, n):
            f[i][0] = max(f[i - 1][0] + energyDrinkA[i], f[i - 1][1])
            f[i][1] = max(f[i - 1][1] + energyDrinkB[i], f[i - 1][0])
        return max(f[n - 1])

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxEnergyBoost([1, 3, 1], [3, 1, 1]) == 5
        assert self.maxEnergyBoost([4, 1, 1], [1, 1, 3]) == 7
