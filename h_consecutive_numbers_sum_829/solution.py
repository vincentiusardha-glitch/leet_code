class Solution:
    def consecutiveNumbersSum(self, n: int) -> int:
        count = 0
        length = 1
        while n > 0:
            if n % length == 0:
                count += 1
            n -= length
            length += 1
        return count

    def run(self):
        # Time Complexity: O(sqrt(n))
        # Space Complexity: O(1)

        assert self.consecutiveNumbersSum(5) == 2
        assert self.consecutiveNumbersSum(9) == 3
        assert self.consecutiveNumbersSum(15) == 4
        assert self.consecutiveNumbersSum(1) == 1
