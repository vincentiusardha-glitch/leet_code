class Solution:
    def superEggDrop(self, k: int, n: int) -> int:
        covered = [0] * (k + 1)
        moves = 0
        while covered[k] < n:
            moves += 1
            for eggs in range(k, 0, -1):
                # Lower floors if broken, this floor and higher floors if intact.
                covered[eggs] += 1 + covered[eggs - 1]
        return moves

    def run(self):
        # Time Complexity: O(k * answer)
        # Space Complexity: O(k)

        assert self.superEggDrop(1, 2) == 2
        assert self.superEggDrop(2, 6) == 3
        assert self.superEggDrop(3, 14) == 4
