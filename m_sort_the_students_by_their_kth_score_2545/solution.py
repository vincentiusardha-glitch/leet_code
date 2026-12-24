# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2545.Sort%20the%20Students%20by%20Their%20Kth%20Score


class Solution:
    def sortTheStudents(self, score: list[list[int]], k: int) -> list[list[int]]:
        return sorted(score, key=lambda x: -x[k])

    def run(self):
        # Time Complexity: O(mlog(m))
        # Space Complexity: O(log(m))

        assert self.sortTheStudents([[10, 6, 9, 1], [7, 5, 11, 2], [4, 8, 3, 15]], 2) == [[7, 5, 11, 2], [10, 6, 9, 1], [4, 8, 3, 15]]
        assert self.sortTheStudents([[3, 4], [5, 6]], 0) == [[5, 6], [3, 4]]
