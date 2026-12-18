# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1944.Number%20of%20Visible%20People%20in%20a%20Queue


class Solution:
    def canSeePersonsCount(self, heights: list[int]) -> list[int]:
        n = len(heights)
        ans = [0] * n
        stk = []
        for i in range(n - 1, -1, -1):
            while stk and stk[-1] < heights[i]:
                ans[i] += 1
                stk.pop()
            if stk:
                ans[i] += 1
            stk.append(heights[i])
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.canSeePersonsCount([10, 6, 8, 5, 11, 9]) == [3, 1, 2, 1, 1, 0]
        assert self.canSeePersonsCount([5, 1, 2, 3, 10]) == [4, 1, 1, 1, 0]
