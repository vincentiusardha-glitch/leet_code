# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0786.K-th%20Smallest%20Prime%20Fraction
from heapq import heapify, heappop, heappush


class Solution:
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:
        h = [(1 / y, 0, j + 1) for j, y in enumerate(arr[1:])]
        heapify(h)
        for _ in range(k - 1):
            _, i, j = heappop(h)
            if i + 1 < j:
                heappush(h, (arr[i + 1] / arr[j], i + 1, j))
        return [arr[h[0][1]], arr[h[0][2]]]

    def run(self):
        # Time Complexity: O(n+k*log(n))
        # Space Complexity: O(n)

        assert self.kthSmallestPrimeFraction([1, 2, 3, 5], 3) == [2, 5]
        assert self.kthSmallestPrimeFraction([1, 7], 1) == [1, 7]
