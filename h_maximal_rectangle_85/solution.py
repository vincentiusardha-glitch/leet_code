class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        def area(heights: list[int]) -> int:
            stack = []
            best = 0
            for i, h in enumerate(heights + [0]):
                start = i
                while stack and stack[-1][1] > h:
                    start, prev = stack.pop()
                    best = max(best, prev * (i - start))
                stack.append((start, h))
            return best

        heights = [0] * len(matrix[0])
        answer = 0
        for row in matrix:
            for i, c in enumerate(row):
                heights[i] = heights[i] + 1 if c == "1" else 0
            answer = max(answer, area(heights))
        return answer

    def run(self):
        # Time Complexity: O(rows * columns)
        # Space Complexity: O(columns)

        assert self.maximalRectangle([["1", "1", "1"], ["0", "1", "1"]]) == 4
        assert self.maximalRectangle([["0"]]) == 0
        assert self.maximalRectangle([["1"], ["1"], ["0"]]) == 2
