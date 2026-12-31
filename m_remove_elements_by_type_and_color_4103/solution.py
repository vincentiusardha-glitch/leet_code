# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4103.Remove%20Elements%20by%20Type%20and%20Color


class Solution:
    def canRemoveAll(self, types: list[int], colors: list[int], groupSize: list[int]) -> bool:
        stack = []
        for t, c in zip(types, colors):
            count = 1
            if stack and stack[-1][:2] == (t, c):
                count += stack.pop()[2]
            if count < groupSize[t]:
                stack.append((t, c, count))
        return not stack

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.canRemoveAll([0, 1, 1, 0], [5, 3, 3, 5], [2, 2]) == True
        assert self.canRemoveAll([0, 1, 0], [9, 9, 9], [3, 2]) == False
        assert self.canRemoveAll([2, 0, 1, 2], [7, 5, 4, 7], [3, 1, 2]) == False
