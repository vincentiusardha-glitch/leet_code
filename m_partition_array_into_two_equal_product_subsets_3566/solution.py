# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3566.Partition%20Array%20into%20Two%20Equal%20Product%20Subsets


class Solution:
    def checkEqualPartitions(self, nums: list[int], target: int) -> bool:
        n = len(nums)
        for i in range(1 << n):
            x = y = 1
            for j in range(n):
                if i >> j & 1:
                    x *= nums[j]
                else:
                    y *= nums[j]
            if x == target and y == target:
                return True
        return False

    def run(self):
        # Time Complexity: O(2^nn)
        # Space Complexity: O(1)

        assert self.checkEqualPartitions([3, 1, 6, 8, 4], 24) == True
        assert self.checkEqualPartitions([2, 5, 3, 7], 15) == False
