from functools import cache


class Excel:
    def __init__(self, height: int, width: str):
        self.cells = {}

    def set(self, row: int, column: str, val: int) -> None:
        self.cells[row, column] = val

    def get(self, row: int, column: str) -> int:
        @cache
        def evaluate(key: tuple[int, str]) -> int:
            value = self.cells.get(key, 0)
            if isinstance(value, int):
                return value
            return sum(evaluate(ref) for ref in value)

        return evaluate((row, column))

    def sum(self, row: int, column: str, numbers: list[str]) -> int:
        refs = []
        for item in numbers:
            start, end = item.split(":")[0], item.split(":")[-1]
            for r in range(int(start[1:]), int(end[1:]) + 1):
                for c in range(ord(start[0]), ord(end[0]) + 1):
                    refs.append((r, chr(c)))
        self.cells[row, column] = refs
        return self.get(row, column)


class Solution:
    def run(self):
        # Time Complexity: O(V+E per query for reachable cells and expanded references)
        # Space Complexity: O(V+E)
        s = Excel(3, "C")
        s.set(1, "A", 2)
        assert s.sum(2, "B", ["A1", "A1:B1"]) == 4
        s.set(1, "A", 3)
        assert s.get(2, "B") == 6
        assert s.sum(3, "C", ["B2"]) == 6
        s.set(2, "B", 1)
        assert s.get(3, "C") == 1
