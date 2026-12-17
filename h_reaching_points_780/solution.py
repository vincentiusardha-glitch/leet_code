class Solution:
    def reachingPoints(self, sx: int, sy: int, tx: int, ty: int) -> bool:
        while tx > sx and ty > sy:
            if tx > ty:
                tx %= ty
            else:
                ty %= tx
        return (tx == sx and ty >= sy and (ty - sy) % sx == 0) or (
            ty == sy and tx >= sx and (tx - sx) % sy == 0
        )

    def run(self):
        # Time Complexity: O(log(max(tx,ty)+1))
        # Space Complexity: O(1)

        assert self.reachingPoints(1, 1, 3, 5) == True
        assert self.reachingPoints(1, 1, 2, 2) == False
        assert self.reachingPoints(3, 2, 3, 11) == True
        assert self.reachingPoints(1, 1, 1, 1) == True
