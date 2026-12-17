class Solution:
    def minArea(self, image: list[list[str]], x: int, y: int) -> int:
        m, n = len(image), len(image[0])

        # Connectivity makes occupied rows and columns contiguous.
        def boundary(lo: int, hi: int, columns: bool, occupied: bool) -> int:
            while lo < hi:
                mid = (lo + hi) // 2
                found = (
                    any(row[mid] == "1" for row in image)
                    if columns
                    else "1" in image[mid]
                )
                if found == occupied:
                    hi = mid
                else:
                    lo = mid + 1
            return lo

        left = boundary(0, y, True, True)
        right = boundary(y + 1, n, True, False)
        top = boundary(0, x, False, True)
        bottom = boundary(x + 1, m, False, False)
        return (bottom - top) * (right - left)

    def run(self):
        # Time Complexity: O(m log(n+1) + n log(m+1))
        # Space Complexity: O(1)

        assert self.minArea([list("0010"), list("0110"), list("0100")], 0, 2) == 6
        assert self.minArea([["1"]], 0, 0) == 1
        assert self.minArea([list("0110")], 0, 1) == 2
