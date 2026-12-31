class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        # Each list is indexed by the current streak length minus one.
        scores = [[value] for value in events[0]]
        for row in events[1:]:
            best = [max(options) for options in scores]
            for state, reward in enumerate(row):
                switch = max(best[u] - transitionCost[u][state] for u in range(3) if u != state)
                stay = [score + reward - k * decay[state]
                        for k, score in enumerate(scores[state], 1)]
                scores[state] = [switch + reward] + stay
        return max(map(max, scores))

    def run(self) -> None:
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        costs = [[0, 1, 6], [1, 0, 6], [6, 6, 0]]
        assert self.maxScore([[9, 2, 1], [8, 3, 1], [2, 7, 1], [9, 2, 1]], costs, [4, 1, 1]) == 27
        assert self.maxScore([[5, 1, 1], [1, 8, 1], [5, 1, 1]], [[0, 2, 9], [9, 0, 9], [9, 9, 0]], [1, 1, 1]) == 11
        assert self.maxScore([[-1, -4, -4]] * 2, [[0, 5, 5], [5, 0, 5], [5, 5, 0]], [3] * 3) == -5
