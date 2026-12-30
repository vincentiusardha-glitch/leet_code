# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3315.Construct%20the%20Minimum%20Bitwise%20Array%20II


class Solution:
    def minBitwiseArray(self, nums: list[int]) -> list[int]:
        ans = []
        for x in nums:
            if x == 2:
                ans.append(-1)
            else:
                for i in range(1, 32):
                    if x >> i & 1 ^ 1:
                        ans.append(x ^ 1 << (i - 1))
                        break
        return ans

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(1)

        assert self.minBitwiseArray([2, 3, 5, 7]) == [-1, 1, 4, 3]
        assert self.minBitwiseArray([11, 13, 31]) == [9, 12, 15]
