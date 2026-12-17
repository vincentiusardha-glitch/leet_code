class Solution:
    def findKthNumber(self, n: int, k: int) -> int:
        prefix = 1
        k -= 1
        while k:
            lo, hi = prefix, prefix + 1
            size = 0
            while lo <= n:
                size += min(n + 1, hi) - lo
                lo *= 10
                hi *= 10
            if size <= k:
                k -= size
                prefix += 1
            else:
                prefix *= 10
                k -= 1
        return prefix

    def run(self):
        # Time Complexity: O(log^2(n+1))
        # Space Complexity: O(1)

        assert self.findKthNumber(13, 2) == 10
        assert self.findKthNumber(1, 1) == 1
        assert self.findKthNumber(100, 3) == 100
        assert self.findKthNumber(13, 13) == 9
