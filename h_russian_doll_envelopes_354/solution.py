from bisect import bisect_left


class Solution:
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:
        tails = []
        # Descending heights prevent choosing two envelopes of equal width.
        for _, h in sorted(envelopes, key=lambda item: (item[0], -item[1])):
            i = bisect_left(tails, h)
            if i == len(tails):
                tails.append(h)
            else:
                tails[i] = h
        return len(tails)

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.maxEnvelopes([[5, 4], [6, 4], [6, 7], [2, 3]]) == 3
        assert self.maxEnvelopes([[1, 1], [1, 2]]) == 1
        assert self.maxEnvelopes([[2, 2], [2, 2], [3, 3]]) == 2
