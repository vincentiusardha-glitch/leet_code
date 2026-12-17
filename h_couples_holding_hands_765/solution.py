class Solution:
    def minSwapsCouples(self, row: list[int]) -> int:
        seats = row.copy()
        pos = {x: i for i, x in enumerate(seats)}
        swaps = 0
        for i in range(0, len(row), 2):
            partner = seats[i] ^ 1
            j = pos[partner]
            if j != i + 1:
                other = seats[i + 1]
                seats[i + 1], seats[j] = partner, other
                pos[other], pos[partner] = j, i + 1
                swaps += 1
        return swaps

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minSwapsCouples([0, 2, 1, 3]) == 1
        assert self.minSwapsCouples([3, 2, 0, 1]) == 0
        assert self.minSwapsCouples([0, 2, 4, 1, 3, 5]) == 2
