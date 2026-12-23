# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1738.Find%20Kth%20Largest%20XOR%20Coordinate%20Value
from heapq import nlargest


class Solution:
    def kthLargestValue(self, matrix: list[list[int]], k: int) -> int:
        m, n = len(matrix), len(matrix[0])
        s = [[0] * (n + 1) for _ in range(m + 1)]
        ans = []
        for i in range(m):
            for j in range(n):
                s[i + 1][j + 1] = s[i + 1][j] ^ s[i][j + 1] ^ s[i][j] ^ matrix[i][j]
                ans.append(s[i + 1][j + 1])
        return nlargest(k, ans)[-1]

    def run(self):
        # Time Complexity: O(m*n*log(k+1))
        # Space Complexity: O(m*n)

        assert self.kthLargestValue([[5, 2], [1, 6]], 1) == 7
        assert self.kthLargestValue([[5, 2], [1, 6]], 2) == 5
        assert self.kthLargestValue([[5, 2], [1, 6]], 3) == 4
