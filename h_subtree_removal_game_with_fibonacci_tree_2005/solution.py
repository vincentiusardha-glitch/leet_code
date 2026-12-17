class Solution:
    def findGameWinner(self, n: int) -> bool:
        # The root is a losing move. Its two subtrees form a normal-play sum.
        a, b = 0, 1
        for _ in range(2, n):
            a, b = b, 1 + (a ^ b)
        return n > 1 and a != b

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.findGameWinner(3) is True
        assert self.findGameWinner(1) is False
        assert self.findGameWinner(2) is True
