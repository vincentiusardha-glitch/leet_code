# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2018.Check%20if%20Word%20Can%20Be%20Placed%20In%20Crossword


class Solution:
    def placeWordInCrossword(self, board: list[list[str]], word: str) -> bool:
        def check(i, j, a, b):
            x, y = i + a * k, j + b * k
            if 0 <= x < m and 0 <= y < n and board[x][y] != '#':
                return False
            for c in word:
                if (
                    i < 0
                    or i >= m
                    or j < 0
                    or j >= n
                    or (board[i][j] != ' ' and board[i][j] != c)
                ):
                    return False
                i, j = i + a, j + b
            return True

        m, n = len(board), len(board[0])
        k = len(word)
        for i in range(m):
            for j in range(n):
                left_to_right = (j == 0 or board[i][j - 1] == '#') and check(i, j, 0, 1)
                right_to_left = (j == n - 1 or board[i][j + 1] == '#') and check(
                    i, j, 0, -1
                )
                up_to_down = (i == 0 or board[i - 1][j] == '#') and check(i, j, 1, 0)
                down_to_up = (i == m - 1 or board[i + 1][j] == '#') and check(
                    i, j, -1, 0
                )
                if left_to_right or right_to_left or up_to_down or down_to_up:
                    return True
        return False

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(1)

        assert self.placeWordInCrossword([['#', ' ', '#'], [' ', ' ', '#'], ['#', 'c', ' ']], 'abc') == True
        assert self.placeWordInCrossword([[' ', '#', 'a'], [' ', '#', 'c'], [' ', '#', 'a']], 'ac') == False
        assert self.placeWordInCrossword([['#', ' ', '#'], [' ', ' ', '#'], ['#', ' ', 'c']], 'ca') == True
