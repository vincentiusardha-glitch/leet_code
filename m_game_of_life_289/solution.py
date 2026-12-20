# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0289.Game%20of%20Life


class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        m, n = len(board), len(board[0])
        for i in range(m):
            for j in range(n):
                live = -board[i][j]
                for x in range(i - 1, i + 2):
                    for y in range(j - 1, j + 2):
                        if 0 <= x < m and 0 <= y < n and board[x][y] > 0:
                            live += 1
                if board[i][j] and (live < 2 or live > 3):
                    board[i][j] = 2
                if board[i][j] == 0 and live == 3:
                    board[i][j] = -1
        for i in range(m):
            for j in range(n):
                if board[i][j] == 2:
                    board[i][j] = 0
                elif board[i][j] == -1:
                    board[i][j] = 1

    def run(self):
        # Time Complexity: O(m*n)
        # Space Complexity: O(m*n)

        items = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
        self.gameOfLife(items)
        assert items == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]
        items = [[1, 1], [1, 0]]
        self.gameOfLife(items)
        assert items == [[1, 1], [1, 1]]
