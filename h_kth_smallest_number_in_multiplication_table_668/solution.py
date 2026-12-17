class Solution:
    def findKthNumber(self, m: int, n: int, k: int) -> int:
        m, n = sorted((m, n))
        lo, hi = 1, m * n
        while lo < hi:
            mid = (lo + hi) // 2
            if sum(min(n, mid // i) for i in range(1, m + 1)) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo

    def run(self):
        # Time Complexity: O(min(m,n) log(mn+1))
        # Space Complexity: O(1)

        assert self.findKthNumber(3, 3, 5) == 3
        assert self.findKthNumber(2, 3, 6) == 6
        assert self.findKthNumber(1, 1, 1) == 1
