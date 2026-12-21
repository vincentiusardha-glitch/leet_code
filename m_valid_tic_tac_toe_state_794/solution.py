# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0794.Valid%20Tic-Tac-Toe%20State


class Solution:
    def validTicTacToe(self, board: list[str]) -> bool:
        def win(x):
            for i in range(3):
                if all(board[i][j] == x for j in range(3)):
                    return True
                if all(board[j][i] == x for j in range(3)):
                    return True
            if all(board[i][i] == x for i in range(3)):
                return True
            return all(board[i][2 - i] == x for i in range(3))

        x = sum(board[i][j] == 'X' for i in range(3) for j in range(3))
        o = sum(board[i][j] == 'O' for i in range(3) for j in range(3))
        if x != o and x - 1 != o:
            return False
        if win('X') and x - 1 != o:
            return False
        return not (win('O') and x != o)

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.validTicTacToe(['O  ', '   ', '   ']) == False
        assert self.validTicTacToe(['XOX', ' X ', '   ']) == False
        assert self.validTicTacToe(['XOX', 'O O', 'XOX']) == True
