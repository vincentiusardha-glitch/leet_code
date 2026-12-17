from collections import Counter, defaultdict, deque


class Solution:
    def shortestPathAllKeys(self, grid: list[str]) -> int:
        target = 0
        for i, row in enumerate(grid):
            for j, c in enumerate(row):
                if c == "@":
                    start = (i, j, 0)
                if c.islower():
                    target |= 1 << (ord(c) - 97)
        queue = deque([(*start, 0)])
        seen = {start}
        while queue:
            i, j, keys, d = queue.popleft()
            if keys == target:
                return d
            for x, y in ((i - 1, j), (i + 1, j), (i, j + 1), (i, j - 1)):
                if not (0 <= x < len(grid) and 0 <= y < len(grid[0])):
                    continue
                c = grid[x][y]
                if c == "#":
                    continue
                if c.isupper() and not keys & (1 << (ord(c) - 65)):
                    continue
                mask = keys | (1 << (ord(c) - 97)) if c.islower() else keys
                state = (x, y, mask)
                if state not in seen:
                    seen.add(state)
                    queue.append((*state, d + 1))
        return -1

    def run(self):
        # Time Complexity: O(mn * 2^k)
        # Space Complexity: O(mn * 2^k)

        assert self.shortestPathAllKeys(["@.aA"]) == 2
        assert self.shortestPathAllKeys(["@Aa"]) == -1
        assert self.shortestPathAllKeys(["@.a..", "###.#", "b.A.B"]) == 8
