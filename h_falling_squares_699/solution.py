class Solution:
    def fallingSquares(self, positions: list[list[int]]) -> list[int]:
        surfaces = []
        answer = []
        highest = 0
        for left, side in positions:
            right = left + side
            base = max((h for a, b, h in surfaces if a < right and left < b), default=0)
            surfaces.append((left, right, base + side))
            highest = max(highest, base + side)
            answer.append(highest)
        return answer

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.fallingSquares([[1, 2], [2, 3], [6, 1]]) == [2, 5, 5]
        assert self.fallingSquares([[1, 2], [3, 2]]) == [2, 2]
