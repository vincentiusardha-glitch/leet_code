from collections import Counter, defaultdict, deque


class Solution:
    def cutOffTree(self, forest: list[list[int]]) -> int:
        if not forest[0][0]:
            return -1
        trees = sorted(
            (v, i, j)
            for i, row in enumerate(forest)
            for j, v in enumerate(row)
            if v > 1
        )
        start = (0, 0)
        steps = 0
        for _, a, b in trees:
            queue = deque([(*start, 0)])
            seen = {start}
            while queue:
                i, j, d = queue.popleft()
                if (i, j) == (a, b):
                    steps += d
                    start = (a, b)
                    break
                for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                    if (
                        0 <= x < len(forest)
                        and 0 <= y < len(forest[0])
                        and forest[x][y]
                        and (x, y) not in seen
                    ):
                        seen.add((x, y))
                        queue.append((x, y, d + 1))
            else:
                return -1
        return steps

    def run(self):
        # Time Complexity: O(T*m*n for T trees)
        # Space Complexity: O(m*n)

        assert self.cutOffTree([[1, 2, 3], [0, 0, 4], [7, 6, 5]]) == 6
        assert self.cutOffTree([[1, 2], [0, 0], [3, 1]]) == -1
        assert self.cutOffTree([[2]]) == 0
