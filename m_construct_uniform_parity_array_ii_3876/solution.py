# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3876.Construct%20Uniform%20Parity%20Array%20II


class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        mn = min((x for x in nums1 if x & 1), default=None)
        return mn is None or all(x >= mn for x in nums1 if x & 1 == 0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.uniformArray([1, 4, 7]) == True
        assert self.uniformArray([2, 3]) == False
        assert self.uniformArray([4, 6]) == True
