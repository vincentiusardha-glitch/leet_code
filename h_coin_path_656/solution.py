class Solution:
    def cheapestJump(self, coins: list[int], maxJump: int) -> list[int]:
        n = len(coins)
        cost = [float("inf")] * n
        next_cell = [n] * n
        for i in reversed(range(n)):
            if coins[i] < 0:
                continue
            if i == n - 1:
                cost[i] = coins[i]
            for j in range(i + 1, min(n, i + maxJump + 1)):
                if coins[i] + cost[j] < cost[i]:
                    cost[i] = coins[i] + cost[j]
                    next_cell[i] = j
        if cost[0] == float("inf"):
            return []
        result = []
        i = 0
        while i < n:
            result.append(i + 1)
            i = next_cell[i]
        return result

    def run(self):
        # Time Complexity: O(n * maxJump)
        # Space Complexity: O(n)

        assert self.cheapestJump([1, -1, 2], 2) == [1, 3]
        assert self.cheapestJump([1, -1, 2], 1) == []
        assert self.cheapestJump([0, 0, 0], 2) == [1, 2, 3]
