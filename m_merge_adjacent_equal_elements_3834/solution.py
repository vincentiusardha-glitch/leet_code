# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3834.Merge%20Adjacent%20Equal%20Elements


class Solution:
    def mergeAdjacent(self, nums: list[int]) -> list[int]:
        stk = []
        for x in nums:
            stk.append(x)
            while len(stk) > 1 and stk[-1] == stk[-2]:
                stk.append(stk.pop() + stk.pop())
        return stk

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.mergeAdjacent([3, 1, 1, 2]) == [3, 4]
        assert self.mergeAdjacent([2, 2, 4]) == [8]
        assert self.mergeAdjacent([3, 7, 5]) == [3, 7, 5]
