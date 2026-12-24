# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2358.Maximum%20Number%20of%20Groups%20Entering%20a%20Competition
from bisect import bisect_right


class Solution:
    def maximumGroups(self, grades: list[int]) -> int:
        n = len(grades)
        return bisect_right(range(n + 1), n * 2, key=lambda x: x * x + x) - 1

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.maximumGroups([10, 6, 12, 7, 3, 5]) == 3
        assert self.maximumGroups([8, 8]) == 1
