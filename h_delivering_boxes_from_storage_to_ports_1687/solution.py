# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1687.Delivering%20Boxes%20from%20Storage%20to%20Ports
from collections import deque
from itertools import accumulate, pairwise


class Solution:
    def boxDelivering(
        self, boxes: list[list[int]], portsCount: int, maxBoxes: int, maxWeight: int
    ) -> int:
        n = len(boxes)
        ws = list(accumulate((box[1] for box in boxes), initial=0))
        c = [int(a != b) for a, b in pairwise(box[0] for box in boxes)]
        cs = list(accumulate(c, initial=0))
        # For a trip [j, i), minimize cost[j] - cs[j] over feasible starts.
        candidates = deque([(0, 0)])
        for i in range(1, n + 1):
            while (
                i - candidates[0][0] > maxBoxes
                or ws[i] - ws[candidates[0][0]] > maxWeight
            ):
                candidates.popleft()
            cost = candidates[0][1] + cs[i - 1] + 2
            if i == n:
                return cost
            score = cost - cs[i]
            while candidates and candidates[-1][1] >= score:
                candidates.pop()
            candidates.append((i, score))
        return 0

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.boxDelivering([[1, 1], [2, 1], [1, 1]], 2, 3, 3) == 4
        assert (
            self.boxDelivering([[1, 2], [3, 3], [3, 1], [3, 1], [2, 4]], 3, 3, 6) == 6
        )
        assert (
            self.boxDelivering(
                [[1, 4], [1, 2], [2, 1], [2, 1], [3, 2], [3, 4]], 3, 6, 7
            )
            == 6
        )
        assert self.boxDelivering([[1, 1]] * 40000, 1, 40000, 40000) == 2
