# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0900.RLE%20Iterator


class RLEIterator:
    def __init__(self, encoding: list[int]):
        self.encoding = encoding
        self.i = 0
        self.j = 0

    def next(self, n: int) -> int:
        while self.i < len(self.encoding):
            if self.encoding[self.i] - self.j < n:
                n -= self.encoding[self.i] - self.j
                self.i += 2
                self.j = 0
            else:
                self.j += n
                return self.encoding[self.i + 1]
        return -1


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = RLEIterator([3, 8, 0, 9, 2, 5])
        assert obj.next(2) == 8
        assert obj.next(1) == 8
        assert obj.next(1) == 5
        assert obj.next(2) == -1
