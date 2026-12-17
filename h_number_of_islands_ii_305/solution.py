class Solution:
    def numIslands2(self, m: int, n: int, positions: list[list[int]]) -> list[int]:
        parent = {}
        size = {}

        def find(a: int) -> int:
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        count = 0
        answer = []
        for i, j in positions:
            cell = i * n + j
            if cell not in parent:
                parent[cell] = cell
                size[cell] = 1
                count += 1
                for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                    neighbor = x * n + y
                    if not (0 <= x < m and 0 <= y < n and neighbor in parent):
                        continue
                    a, b = find(cell), find(neighbor)
                    if a == b:
                        continue
                    if size[a] < size[b]:
                        a, b = b, a
                    parent[b] = a
                    size[a] += size[b]
                    count -= 1
            answer.append(count)
        return answer

    def run(self):
        # Time Complexity: O(k alpha(k)) amortized for k operations
        # Space Complexity: O(k)

        assert self.numIslands2(3, 3, [[0, 1], [2, 1], [1, 1]]) == [1, 2, 1]
        assert self.numIslands2(1, 1, [[0, 0], [0, 0]]) == [1, 1]
        assert self.numIslands2(2, 2, [[0, 0], [1, 1], [0, 1], [1, 0]]) == [1, 2, 1, 1]
