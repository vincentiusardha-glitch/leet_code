# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3589.Count%20Prime-Gap%20Balanced%20Subarrays
from math import isqrt
from collections import deque


class Solution:
    def primeSubarray(self, nums: list[int], k: int) -> int:
        limit = max(nums)
        prime = [False, False] + [True] * (limit - 1)
        for i in range(2, isqrt(limit) + 1):
            if prime[i]:
                for j in range(i * i, limit + 1, i):
                    prime[j] = False
        low, high = deque(), deque()
        prev = last = -1
        left = ans = 0
        for i, x in enumerate(nums):
            if prime[x]:
                prev, last = last, i
                while low and nums[low[-1]] >= x:
                    low.pop()
                while high and nums[high[-1]] <= x:
                    high.pop()
                low.append(i)
                high.append(i)
                while nums[high[0]] - nums[low[0]] > k:
                    left = (low if low[0] < high[0] else high).popleft() + 1
            ans += max(0, prev - left + 1)
        return ans

    def run(self):
        # Time Complexity: O(n+M*log(log(M+2)))
        # Space Complexity: O(n+M)

        assert self.primeSubarray([1, 2, 3], 1) == 2
        assert self.primeSubarray([2, 3, 5, 7], 3) == 4
