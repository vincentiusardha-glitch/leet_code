# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0898.Bitwise%20ORs%20of%20Subarrays


class Solution:
    def subarrayBitwiseORs(self, arr: list[int]) -> int:
        ans = set()
        s = set()
        for x in arr:
            s = {x | y for y in s} | {x}
            ans |= s
        return len(ans)

    def run(self):
        # Time Complexity: O(n*32)
        # Space Complexity: O(n*32)

        assert self.subarrayBitwiseORs([0]) == 1
        assert self.subarrayBitwiseORs([1, 1, 2]) == 3
        assert self.subarrayBitwiseORs([1, 2, 4]) == 6
