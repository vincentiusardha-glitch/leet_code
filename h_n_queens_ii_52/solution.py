class Solution:
    def totalNQueens(self, n: int) -> int:
        columns = set()
        rising = set()
        falling = set()

        def search(row: int) -> int:
            if row == n:
                return 1
            total = 0
            for col in range(n):
                if col in columns or row + col in rising or row - col in falling:
                    continue
                columns.add(col)
                rising.add(row + col)
                falling.add(row - col)
                total += search(row + 1)
                columns.remove(col)
                rising.remove(row + col)
                falling.remove(row - col)
            return total

        return search(0)

    def run(self):
        # Time Complexity: O(n * n!)
        # Space Complexity: O(n)

        assert self.totalNQueens(4) == 2
        assert self.totalNQueens(3) == 0
        assert self.totalNQueens(1) == 1
        assert self.totalNQueens(8) == 92
