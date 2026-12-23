# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2100.Find%20Good%20Days%20to%20Rob%20the%20Bank


class Solution:
    def goodDaysToRobBank(self, security: list[int], time: int) -> list[int]:
        n = len(security)
        if n <= time * 2:
            return []
        left, right = [0] * n, [0] * n
        for i in range(1, n):
            if security[i] <= security[i - 1]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if security[i] <= security[i + 1]:
                right[i] = right[i + 1] + 1
        return [i for i in range(n) if time <= min(left[i], right[i])]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.goodDaysToRobBank([5, 3, 3, 3, 5, 6, 2], 2) == [2, 3]
        assert self.goodDaysToRobBank([1, 1, 1, 1, 1], 0) == [0, 1, 2, 3, 4]
        assert self.goodDaysToRobBank([1, 2, 3, 4, 5, 6], 2) == []
