class Solution:
    def movesToChessboard(self, board: list[list[int]]) -> int:
        n = len(board)
        for i in range(n):
            for j in range(n):
                if board[i][j] ^ board[i][0] ^ board[0][j] ^ board[0][0]:
                    return -1
        moves = 0
        for line in (board[0], [row[0] for row in board]):
            if abs(n - 2 * sum(line)) > 1:
                return -1
            wrong = sum(x != i % 2 for i, x in enumerate(line))
            if n % 2:
                if wrong % 2:
                    wrong = n - wrong
            else:
                wrong = min(wrong, n - wrong)
            moves += wrong // 2
        return moves

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert (
            self.movesToChessboard(
                [[0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1], [1, 0, 0, 1]]
            )
            == 2
        )
        assert self.movesToChessboard([[1, 0], [1, 0]]) == -1
        assert self.movesToChessboard([[0, 1], [1, 0]]) == 0
