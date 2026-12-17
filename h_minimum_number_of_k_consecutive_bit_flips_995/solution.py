from collections import Counter, defaultdict, deque


class Solution:
    def minKBitFlips(self, nums: list[int], k: int) -> int:
        ends = deque()
        moves = 0
        for i, x in enumerate(nums):
            if ends and ends[0] == i:
                ends.popleft()
            if x == len(ends) % 2:
                if i + k > len(nums):
                    return -1
                ends.append(i + k)
                moves += 1
        return moves

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(k)

        assert self.minKBitFlips([0, 1, 0], 1) == 2
        assert self.minKBitFlips([1, 1, 0], 2) == -1
        assert self.minKBitFlips([0, 0, 0, 1, 0, 1, 1, 0], 3) == 3
