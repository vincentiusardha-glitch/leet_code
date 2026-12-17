class Solution:
    def minCostII(self, costs: list[list[int]]) -> int:
        prev = costs[0]
        for row in costs[1:]:
            first = min(range(len(prev)), key=prev.__getitem__)
            second = min(x for i, x in enumerate(prev) if i != first)
            prev = [
                cost + (second if i == first else prev[first])
                for i, cost in enumerate(row)
            ]
        return min(prev)

    def run(self):
        # Time Complexity: O(n * k)
        # Space Complexity: O(k)

        assert self.minCostII([[1, 5, 3], [2, 9, 4]]) == 5
        assert self.minCostII([[1, 1], [1, 1]]) == 2
        assert self.minCostII([[5, 2]]) == 2
