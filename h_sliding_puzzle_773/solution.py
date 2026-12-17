from collections import Counter, defaultdict, deque


class Solution:
    def slidingPuzzle(self, board: list[list[int]]) -> int:
        start = tuple(board[0] + board[1])
        queue = deque([(start, 0)])
        seen = {start}
        neighbors = ((1, 3), (0, 2, 4), (1, 5), (0, 4), (1, 3, 5), (2, 4))
        while queue:
            state, d = queue.popleft()
            if state == (1, 2, 3, 4, 5, 0):
                return d
            i = state.index(0)
            for j in neighbors[i]:
                data = list(state)
                data[i], data[j] = data[j], data[i]
                nxt = tuple(data)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, d + 1))
        return -1

    def run(self):
        # Time Complexity: O(6!)
        # Space Complexity: O(6!)

        assert self.slidingPuzzle([[1, 2, 3], [4, 0, 5]]) == 1
        assert self.slidingPuzzle([[1, 2, 3], [5, 4, 0]]) == -1
        assert self.slidingPuzzle([[4, 1, 2], [5, 0, 3]]) == 5
