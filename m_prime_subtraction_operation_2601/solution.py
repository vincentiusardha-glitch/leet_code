# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2601.Prime%20Subtraction%20Operation
from bisect import bisect_right


class Solution:
    def primeSubOperation(self, nums: list[int]) -> bool:
        p = []
        for i in range(2, max(nums)):
            for j in p:
                if i % j == 0:
                    break
            else:
                p.append(i)

        n = len(nums)
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                continue
            j = bisect_right(p, nums[i] - nums[i + 1])
            if j == len(p) or p[j] >= nums[i]:
                return False
            nums[i] -= p[j]
        return True

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.primeSubOperation([4, 9, 6, 10]) == True
        assert self.primeSubOperation([6, 8, 11, 12]) == True
        assert self.primeSubOperation([5, 8, 3]) == False
