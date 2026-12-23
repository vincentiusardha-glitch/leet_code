# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1894.Find%20the%20Student%20that%20Will%20Replace%20the%20Chalk


class Solution:
    def chalkReplacer(self, chalk: list[int], k: int) -> int:
        s = sum(chalk)
        k %= s
        for i, x in enumerate(chalk):
            if k < x:
                return i
            k -= x

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.chalkReplacer([5, 1, 5], 22) == 0
        assert self.chalkReplacer([3, 4, 1, 2], 25) == 1
