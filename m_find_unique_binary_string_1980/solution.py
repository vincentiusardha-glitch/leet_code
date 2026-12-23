# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1980.Find%20Unique%20Binary%20String
from itertools import count


class Solution:
    def findDifferentBinaryString(self, nums: list[str]) -> str:
        mask = 0
        for x in nums:
            mask |= 1 << x.count("1")
        for i in count(0):
            if mask >> i & 1 ^ 1:
                return "1" * i + "0" * (len(nums) - i)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        for nums in [["01", "10"], ["00", "01"], ["111", "011", "001"]]:
            result = self.findDifferentBinaryString(nums)
            assert result not in nums and len(result) == len(nums) and set(result) <= {"0", "1"}
