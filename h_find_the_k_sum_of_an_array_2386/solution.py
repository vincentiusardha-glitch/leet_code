# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2386.Find%20the%20K-Sum%20of%20an%20Array
from heapq import heappop, heappush


class Solution:
    def kSum(self, nums: list[int], k: int) -> int:
        mx = 0
        for i, x in enumerate(nums):
            if x > 0:
                mx += x
            else:
                nums[i] = -x
        nums.sort()
        h = [(0, 0)]
        for _ in range(k - 1):
            s, i = heappop(h)
            if i < len(nums):
                heappush(h, (s + nums[i], i + 1))
                if i:
                    heappush(h, (s + nums[i] - nums[i - 1], i + 1))
        return mx - h[0][0]

    def run(self):
        # Time Complexity: O(n log n+k log k)
        # Space Complexity: O(n+k)

        assert self.kSum([2, 4, -2], 5) == 2
        assert self.kSum([1, -2, 3, 4, -10, 12], 16) == 10
