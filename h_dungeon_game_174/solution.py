class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        n = len(dungeon[0])
        need = [float("inf")] * (n + 1)
        need[n - 1] = 1
        for row in reversed(dungeon):
            for j in reversed(range(n)):
                need[j] = max(1, min(need[j], need[j + 1]) - row[j])
        return need[0]

    def run(self):
        # Time Complexity: O(m * n)
        # Space Complexity: O(n)

        assert self.calculateMinimumHP([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]) == 7
        assert self.calculateMinimumHP([[0]]) == 1
        assert self.calculateMinimumHP([[-5]]) == 6
