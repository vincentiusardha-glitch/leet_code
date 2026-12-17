class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        answers = []
        board = []
        columns = set()
        rising = set()
        falling = set()

        def search(row: int) -> int:
            if row == n:
                answers.append(board.copy())
                return 1
            total = 0
            for col in range(n):
                if col in columns or row + col in rising or row - col in falling:
                    continue
                columns.add(col)
                rising.add(row + col)
                falling.add(row - col)
                board.append("." * col + "Q" + "." * (n - col - 1))
                total += search(row + 1)
                board.pop()
                columns.remove(col)
                rising.remove(row + col)
                falling.remove(row - col)
            return total

        search(0)
        return answers

    def run(self):
        # Time Complexity: O(n * n! + solutions * n^2)
        # Space Complexity: O(n^2) excluding output

        assert self.solveNQueens(4) == [
            [".Q..", "...Q", "Q...", "..Q."],
            ["..Q.", "Q...", "...Q", ".Q.."],
        ]
        assert self.solveNQueens(1) == [["Q"]]
        assert self.solveNQueens(2) == []
