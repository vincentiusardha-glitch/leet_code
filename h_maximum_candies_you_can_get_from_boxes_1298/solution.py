# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1298.Maximum%20Candies%20You%20Can%20Get%20from%20Boxes
from collections import deque


class Solution:
    def maxCandies(
        self,
        status: list[int],
        candies: list[int],
        keys: list[list[int]],
        containedBoxes: list[list[int]],
        initialBoxes: list[int],
    ) -> int:
        q = deque()
        has, took = set(initialBoxes), set()
        ans = 0

        for box in initialBoxes:
            if status[box]:
                q.append(box)
                took.add(box)
                ans += candies[box]
        while q:
            box = q.popleft()
            for k in keys[box]:
                if not status[k]:
                    status[k] = 1
                    if k in has and k not in took:
                        q.append(k)
                        took.add(k)
                        ans += candies[k]

            for b in containedBoxes[box]:
                has.add(b)
                if status[b] and b not in took:
                    q.append(b)
                    took.add(b)
                    ans += candies[b]
        return ans

    def run(self):
        # Time Complexity: O(n+e)
        # Space Complexity: O(n+e)

        assert (
            self.maxCandies(
                [1, 0, 1, 0],
                [7, 5, 4, 100],
                [[], [], [1], []],
                [[1, 2], [3], [], []],
                [0],
            )
            == 16
        )
        assert (
            self.maxCandies(
                [1, 0, 0, 0, 0, 0],
                [1, 1, 1, 1, 1, 1],
                [[1, 2, 3, 4, 5], [], [], [], [], []],
                [[1, 2, 3, 4, 5], [], [], [], [], []],
                [0],
            )
            == 6
        )
