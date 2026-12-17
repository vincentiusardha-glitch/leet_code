from collections import Counter, defaultdict, deque


class Solution:
    def catMouseGame(self, graph: list[list[int]]) -> int:
        n = len(graph)
        outcome = {}
        remaining = {}
        queue = deque()

        def resolve(state: tuple[int, int, int], winner: int) -> None:
            outcome[state] = winner
            queue.append(state)

        for m in range(n):
            for c in range(1, n):
                remaining[m, c, 1] = len(graph[m])
                remaining[m, c, 2] = len(graph[c]) - (0 in graph[c])
                for turn in (1, 2):
                    if m == 0:
                        resolve((m, c, turn), 1)
                    elif m == c:
                        resolve((m, c, turn), 2)
        # Propagate forced outcomes backward. Unresolved cycles are draws.
        while queue:
            m, c, turn = queue.popleft()
            winner = outcome[m, c, turn]
            if turn == 1:
                parents = [(m, p, 2) for p in graph[c] if p]
            else:
                parents = [(p, c, 1) for p in graph[m]]
            for state in parents:
                if state in outcome:
                    continue
                remaining[state] -= 1
                if state[2] == winner or remaining[state] == 0:
                    resolve(state, winner)
        return outcome.get((1, 2, 1), 0)

    def run(self):
        # Time Complexity: O(n * E)
        # Space Complexity: O(n^2)

        assert self.catMouseGame([[1], [0, 2], [1]]) == 1
        assert self.catMouseGame([[2], [2], [0, 1]]) == 2
        assert (
            self.catMouseGame([[2, 5], [3], [0, 4, 5], [1, 4, 5], [2, 3], [0, 2, 3]])
            == 0
        )
