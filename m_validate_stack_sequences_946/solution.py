# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0946.Validate%20Stack%20Sequences


class Solution:
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:
        stk = []
        i = 0
        for x in pushed:
            stk.append(x)
            while stk and stk[-1] == popped[i]:
                stk.pop()
                i += 1
        return i == len(popped)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.validateStackSequences([1, 2, 3, 4, 5], [4, 5, 3, 2, 1]) == True
        assert self.validateStackSequences([1, 2, 3, 4, 5], [4, 3, 5, 1, 2]) == False
