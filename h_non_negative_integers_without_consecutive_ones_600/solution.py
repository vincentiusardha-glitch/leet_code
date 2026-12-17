class Solution:
    def findIntegers(self, n: int) -> int:
        ways = [1, 2]
        for _ in range(2, n.bit_length()):
            ways.append(ways[-1] + ways[-2])
        total = previous = 0
        for i in reversed(range(n.bit_length())):
            bit = (n >> i) & 1
            if bit:
                total += ways[i]
                if previous:
                    return total
            previous = bit
        return total + 1

    def run(self):
        # Time Complexity: O(log n)
        # Space Complexity: O(log n)

        assert self.findIntegers(5) == 5
        assert self.findIntegers(1) == 2
        assert self.findIntegers(8) == 6
