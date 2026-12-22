# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1282.Group%20the%20People%20Given%20the%20Group%20Size%20They%20Belong%20To
from collections import defaultdict


class Solution:
    def groupThePeople(self, groupSizes: list[int]) -> list[list[int]]:
        g = defaultdict(list)
        for i, v in enumerate(groupSizes):
            g[v].append(i)
        return [v[j : j + i] for i, v in g.items() for j in range(0, len(v), i)]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        sizes = [3,3,3,3,3,1,3]
        groups = self.groupThePeople(sizes)
        assert sorted(i for g in groups for i in g) == list(range(7))
        assert all(len(g) == sizes[i] for g in groups for i in g)
