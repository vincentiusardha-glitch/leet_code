class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []
        for i, row in enumerate(board):
            for j, c in enumerate(row):
                box = i // 3 * 3 + j // 3
                if c == ".":
                    empty.append((i, j, box))
                else:
                    rows[i].add(c)
                    cols[j].add(c)
                    boxes[box].add(c)

        def solve(index: int) -> bool:
            if index == len(empty):
                return True
            i, j, b = empty[index]
            for c in "123456789":
                if c in rows[i] or c in cols[j] or c in boxes[b]:
                    continue
                board[i][j] = c
                rows[i].add(c)
                cols[j].add(c)
                boxes[b].add(c)
                if solve(index + 1):
                    return True
                rows[i].remove(c)
                cols[j].remove(c)
                boxes[b].remove(c)
            board[i][j] = "."
            return False

        solve(0)

    def run(self):
        # Time Complexity: O(9^e) for e empty cells
        # Space Complexity: O(e + 81)
        board = list(
            map(
                list,
                [
                    "53..7....",
                    "6..195...",
                    ".98....6.",
                    "8...6...3",
                    "4..8.3..1",
                    "7...2...6",
                    ".6....28.",
                    "...419..5",
                    "....8..79",
                ],
            )
        )
        expected = list(
            map(
                list,
                [
                    "534678912",
                    "672195348",
                    "198342567",
                    "859761423",
                    "426853791",
                    "713924856",
                    "961537284",
                    "287419635",
                    "345286179",
                ],
            )
        )
        self.solveSudoku(board)
        assert board == expected
        assert self.solveSudoku(board) == None
        assert board == expected
