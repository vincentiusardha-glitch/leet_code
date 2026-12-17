class Solution:
    def maxChunksToSorted(self, arr: list[int]) -> int:
        maxima = []
        for x in arr:
            largest = x
            while maxima and maxima[-1] > x:
                largest = max(largest, maxima.pop())
            maxima.append(largest)
        return len(maxima)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxChunksToSorted([2, 1, 3, 4, 4]) == 4
        assert self.maxChunksToSorted([1, 1]) == 2
        assert self.maxChunksToSorted([5, 4, 3, 2, 1]) == 1
