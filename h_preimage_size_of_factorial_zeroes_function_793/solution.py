class Solution:
    def preimageSizeFZF(self, k: int) -> int:
        left, right = 0, 5 * (k + 1)
        while left <= right:
            mid = (left + right) // 2
            x = mid
            zeros = 0
            while x:
                x //= 5
                zeros += x
            if zeros == k:
                return 5
            if zeros < k:
                left = mid + 1
            else:
                right = mid - 1
        return 0

    def run(self):
        # Time Complexity: O(log^2(k+2))
        # Space Complexity: O(1)

        assert self.preimageSizeFZF(0) == 5
        assert self.preimageSizeFZF(5) == 0
        assert self.preimageSizeFZF(6) == 5
