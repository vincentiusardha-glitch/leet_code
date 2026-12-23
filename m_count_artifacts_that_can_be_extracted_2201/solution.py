# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2201.Count%20Artifacts%20That%20Can%20Be%20Extracted


class Solution:
    def digArtifacts(
        self, n: int, artifacts: list[list[int]], dig: list[list[int]]
    ) -> int:
        def check(a: list[int]) -> bool:
            x1, y1, x2, y2 = a
            return all(
                (x, y) in s for x in range(x1, x2 + 1) for y in range(y1, y2 + 1)
            )

        s = {(i, j) for i, j in dig}
        return sum(check(a) for a in artifacts)

    def run(self):
        # Time Complexity: O(m+k)
        # Space Complexity: O(k)

        assert self.digArtifacts(2, [[0, 0, 0, 0], [0, 1, 1, 1]], [[0, 0], [0, 1]]) == 1
        assert self.digArtifacts(2, [[0, 0, 0, 0], [0, 1, 1, 1]], [[0, 0], [0, 1], [1, 1]]) == 2
