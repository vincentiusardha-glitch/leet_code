class Solution:
    def findMinMoves(self, machines: list[int]) -> int:
        average, remainder = divmod(sum(machines), len(machines))
        if remainder:
            return -1
        balance = moves = 0
        for load in machines:
            surplus = load - average
            balance += surplus
            # Both the net flow across this edge and local outgoing work constrain time.
            moves = max(moves, abs(balance), surplus)
        return moves

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.findMinMoves([1, 0, 5]) == 3
        assert self.findMinMoves([0, 2, 0]) == -1
        assert self.findMinMoves([0, 3, 0]) == 2
        assert self.findMinMoves([1, 1]) == 0
