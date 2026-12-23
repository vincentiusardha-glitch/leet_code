# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1689.Partitioning%20Into%20Minimum%20Number%20Of%20Deci-Binary%20Numbers


class Solution:
    def minPartitions(self, n: str) -> int:
        return int(max(n))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minPartitions('32') == 3
        assert self.minPartitions('82734') == 8
        assert self.minPartitions('27346209830709182346') == 9
