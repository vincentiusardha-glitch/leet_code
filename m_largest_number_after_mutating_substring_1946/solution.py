# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1946.Largest%20Number%20After%20Mutating%20Substring


class Solution:
    def maximumNumber(self, num: str, change: list[int]) -> str:
        s = list(num)
        changed = False
        for i, c in enumerate(s):
            d = str(change[int(c)])
            if changed and d < c:
                break
            if d > c:
                changed = True
                s[i] = d
        return "".join(s)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumNumber('132', [9, 8, 5, 0, 3, 6, 4, 2, 6, 8]) == '832'
        assert self.maximumNumber('021', [9, 4, 3, 5, 7, 2, 1, 9, 0, 6]) == '934'
        assert self.maximumNumber('5', [1, 4, 7, 5, 3, 2, 5, 6, 9, 4]) == '5'
