class Solution:
    def tallestBillboard(self, rods: list[int]) -> int:
        # For each signed height difference keep the maximum left height.
        best = {0: 0}
        for x in rods:
            for diff, left in list(best.items()):
                best[diff + x] = max(best.get(diff + x, 0), left + x)
                best[diff - x] = max(best.get(diff - x, 0), left)
        return best[0]

    def run(self):
        # Time Complexity: O(n*S)
        # Space Complexity: O(S)

        assert self.tallestBillboard([1, 2, 3, 6]) == 6
        assert self.tallestBillboard([1, 2]) == 0
        assert self.tallestBillboard([1, 2, 3, 4, 5, 6]) == 10
