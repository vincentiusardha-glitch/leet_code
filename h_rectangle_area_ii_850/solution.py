class Solution:
    def rectangleArea(self, rectangles: list[list[int]]) -> int:
        edges = sorted({x for a, _, b, _ in rectangles for x in (a, b)})
        area = 0
        for left, right in zip(edges, edges[1:]):
            intervals = sorted(
                (y, t) for x, y, r, t in rectangles if x <= left and r >= right
            )
            end = 0
            for y, t in intervals:
                area += (right - left) * max(0, t - max(end, y))
                end = max(end, t)
        return area % 1000000007

    def run(self):
        # Time Complexity: O(n^2 log(n+1))
        # Space Complexity: O(n)

        assert self.rectangleArea([[0, 0, 2, 2], [1, 1, 3, 3]]) == 7
        assert self.rectangleArea([[0, 0, 1, 1], [0, 0, 1, 1]]) == 1
        assert self.rectangleArea([[0, 0, 1000000000, 1000000000]]) == 49
