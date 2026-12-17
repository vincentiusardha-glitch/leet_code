class Solution:
    def intersectionSizeTwo(self, intervals: list[list[int]]) -> int:
        a = b = -1
        count = 0
        for left, right in sorted(intervals, key=lambda x: (x[1], -x[0])):
            if left > b:
                a, b = right - 1, right
                count += 2
            elif left > a:
                a, b = b, right
                count += 1
        return count

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.intersectionSizeTwo([[1, 3], [2, 4]]) == 2
        assert self.intersectionSizeTwo([[1, 2], [3, 4]]) == 4
        assert self.intersectionSizeTwo([[1, 3], [1, 4], [2, 5], [3, 5]]) == 3
