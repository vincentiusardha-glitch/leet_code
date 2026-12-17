class Solution:
    def superpalindromesInRange(self, left: str, right: str) -> int:
        lo, hi = int(left), int(right)
        count = 0
        prefix = 1
        while True:
            s = str(prefix)
            odd = int(s + s[-2::-1])
            if odd * odd > hi:
                break
            for root in (odd, int(s + s[::-1])):
                square = root * root
                if lo <= square <= hi and str(square) == str(square)[::-1]:
                    count += 1
            prefix += 1
        return count

    def run(self):
        # Time Complexity: O(right^0.25 * log(right+1))
        # Space Complexity: O(log(right+1))

        assert self.superpalindromesInRange("4", "1000") == 4
        assert self.superpalindromesInRange("1", "1") == 1
        assert self.superpalindromesInRange("10", "120") == 0
