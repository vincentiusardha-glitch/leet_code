# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2294.Partition%20Array%20Such%20That%20Maximum%20Difference%20Is%20K


class Solution:
    def partitionArray(self, nums: list[int], k: int) -> int:
        nums.sort()
        ans, a = 1, nums[0]
        for b in nums:
            if b - a > k:
                a = b
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.partitionArray([3, 6, 1, 2, 5], 2) == 2
        assert self.partitionArray([1, 2, 3], 1) == 2
        assert self.partitionArray([2, 2, 4, 5], 0) == 3
