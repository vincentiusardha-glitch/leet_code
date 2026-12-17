class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        best = 0
        for i, h in enumerate(heights + [0]):
            start = i
            while stack and stack[-1][1] > h:
                start, prev = stack.pop()
                best = max(best, prev * (i - start))
            stack.append((start, h))
        return best

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.largestRectangleArea([2, 1, 5, 6, 2, 3]) == 10
        assert self.largestRectangleArea([2, 2]) == 4
        assert self.largestRectangleArea([0]) == 0
