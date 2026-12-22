# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0769.Max%20Chunks%20To%20Make%20Sorted


class Solution:
    def maxChunksToSorted(self, arr: list[int]) -> int:
        mx = ans = 0
        for i, v in enumerate(arr):
            mx = max(mx, v)
            if i == mx:
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxChunksToSorted([4, 3, 2, 1, 0]) == 1
        assert self.maxChunksToSorted([1, 0, 2, 3, 4]) == 4
