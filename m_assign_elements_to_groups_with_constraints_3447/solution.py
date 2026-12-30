# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3447.Assign%20Elements%20to%20Groups%20with%20Constraints


class Solution:
    def assignElements(self, groups: list[int], elements: list[int]) -> list[int]:
        mx = max(groups)
        d = [-1] * (mx + 1)
        for j, x in enumerate(elements):
            if x > mx or d[x] != -1:
                continue
            for y in range(x, mx + 1, x):
                if d[y] == -1:
                    d[y] = j
        return [d[x] for x in groups]

    def run(self):
        # Time Complexity: O(Mlog(m)+n)
        # Space Complexity: O(M)

        assert self.assignElements([8, 4, 3, 2, 4], [4, 2]) == [0, 0, -1, 1, 0]
        assert self.assignElements([2, 3, 5, 7], [5, 3, 3]) == [-1, 1, 0, -1]
        assert self.assignElements([10, 21, 30, 41], [2, 1]) == [0, 1, 0, 1]
