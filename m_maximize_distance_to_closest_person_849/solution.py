# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0849.Maximize%20Distance%20to%20Closest%20Person


class Solution:
    def maxDistToClosest(self, seats: list[int]) -> int:
        first = last = None
        d = 0
        for i, c in enumerate(seats):
            if c:
                if last is not None:
                    d = max(d, i - last)
                if first is None:
                    first = i
                last = i
        return max(first, len(seats) - last - 1, d // 2)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxDistToClosest([1, 0, 0, 0, 1, 0, 1]) == 2
        assert self.maxDistToClosest([1, 0, 0, 0]) == 3
        assert self.maxDistToClosest([0, 1]) == 1
