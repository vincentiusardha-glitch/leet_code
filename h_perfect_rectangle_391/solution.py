class Solution:
    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:
        left, bottom, right, top = rectangles[0]
        area = 0
        odd = set()
        for x, y, a, b in rectangles:
            left, bottom = min(left, x), min(bottom, y)
            right, top = max(right, a), max(top, b)
            area += (a - x) * (b - y)
            odd ^= {(x, y), (x, b), (a, y), (a, b)}
        return area == (right - left) * (top - bottom) and odd == {
            (left, bottom),
            (left, top),
            (right, bottom),
            (right, top),
        }

    def run(self):
        # Time Complexity: O(n) expected
        # Space Complexity: O(n)

        assert self.isRectangleCover([[0, 0, 1, 1], [1, 0, 2, 1]]) == True
        assert self.isRectangleCover([[0, 0, 1, 1], [2, 0, 3, 1]]) == False
        assert self.isRectangleCover([[0, 0, 2, 2], [1, 1, 3, 3]]) == False
