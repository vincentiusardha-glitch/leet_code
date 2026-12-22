# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1073.Adding%20Two%20Negabinary%20Numbers


class Solution:
    def addNegabinary(self, arr1: list[int], arr2: list[int]) -> list[int]:
        i, j = len(arr1) - 1, len(arr2) - 1
        c = 0
        ans = []
        while i >= 0 or j >= 0 or c:
            a = 0 if i < 0 else arr1[i]
            b = 0 if j < 0 else arr2[j]
            x = a + b + c
            c = 0
            if x >= 2:
                x -= 2
                c -= 1
            elif x == -1:
                x = 1
                c += 1
            ans.append(x)
            i, j = i - 1, j - 1
        while len(ans) > 1 and ans[-1] == 0:
            ans.pop()
        return ans[::-1]

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(m+n)

        assert self.addNegabinary([1, 1, 1, 1, 1], [1, 0, 1]) == [1, 0, 0, 0, 0]
        assert self.addNegabinary([0], [0]) == [0]
        assert self.addNegabinary([0], [1]) == [1]
