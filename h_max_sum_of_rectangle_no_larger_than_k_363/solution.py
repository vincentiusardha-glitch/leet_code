from itertools import accumulate
from heapq import merge


class Solution:
    def maxSumSubmatrix(self, matrix: list[list[int]], k: int) -> int:
        if len(matrix) > len(matrix[0]):
            matrix = list(zip(*matrix))
        best = -float("inf")
        for top in range(len(matrix)):
            sums = [0] * len(matrix[0])
            for bottom in range(top, len(matrix)):
                sums = [a + b for a, b in zip(sums, matrix[bottom])]

                # At each merge, compare earlier prefixes with later prefixes.
                def search(values: list[int]) -> list[int]:
                    nonlocal best
                    if len(values) == 1:
                        return values
                    mid = len(values) // 2
                    left = search(values[:mid])
                    right = search(values[mid:])
                    i = 0
                    for end in right:
                        while i < len(left) and left[i] < end - k:
                            i += 1
                        if i < len(left):
                            best = max(best, end - left[i])
                    return list(merge(left, right))

                search(list(accumulate(sums, initial=0)))
                if best == k:
                    return k
        return best

    def run(self):
        # Time Complexity: O(min(m,n)^2 * max(m,n) log(max(m,n)+1))
        # Space Complexity: O(m * n)

        assert self.maxSumSubmatrix([[1, 0, 1], [0, -2, 3]], 2) == 2
        assert self.maxSumSubmatrix([[2, 2, -1]], 2) == 2
        assert self.maxSumSubmatrix([[-4], [-2]], -3) == -4
