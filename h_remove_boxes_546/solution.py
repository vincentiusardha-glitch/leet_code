from functools import cache


class Solution:
    def removeBoxes(self, boxes: list[int]) -> int:
        @cache
        def score(left: int, right: int, extra: int) -> int:
            if left > right:
                return 0
            while right > left and boxes[right - 1] == boxes[right]:
                right -= 1
                extra += 1
            best = score(left, right - 1, 0) + (extra + 1) ** 2
            for i in range(left, right):
                if boxes[i] == boxes[right]:
                    # Clear the middle before joining the matching endpoints.
                    best = max(
                        best, score(left, i, extra + 1) + score(i + 1, right - 1, 0)
                    )
            return best

        return score(0, len(boxes) - 1, 0)

    def run(self):
        # Time Complexity: O(n^4)
        # Space Complexity: O(n^3)

        assert self.removeBoxes([1, 2, 1]) == 5
        assert self.removeBoxes([1, 1, 1]) == 9
        assert self.removeBoxes([1, 3, 2, 2, 2, 3, 4, 3, 1]) == 23
