from collections import Counter, defaultdict, deque


class Solution:
    def shortestSubarray(self, nums: list[int], k: int) -> int:
        queue = deque([(0, 0)])
        total = 0
        best = len(nums) + 1
        for i, x in enumerate(nums, 1):
            total += x
            while queue and total - queue[0][1] >= k:
                best = min(best, i - queue.popleft()[0])
            while queue and queue[-1][1] >= total:
                queue.pop()
            queue.append((i, total))
        return best if best <= len(nums) else -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.shortestSubarray([2, -1, 2], 3) == 3
        assert self.shortestSubarray([1, 2], 4) == -1
        assert self.shortestSubarray([84, -37, 32, 40, 95], 167) == 3
