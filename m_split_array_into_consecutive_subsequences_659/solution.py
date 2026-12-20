# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0659.Split%20Array%20into%20Consecutive%20Subsequences
from collections import defaultdict
from heapq import heappop, heappush


class Solution:
    def isPossible(self, nums: list[int]) -> bool:
        d = defaultdict(list)
        for v in nums:
            if h := d[v - 1]:
                heappush(d[v], heappop(h) + 1)
            else:
                heappush(d[v], 1)
        return all(not v or v and v[0] > 2 for v in d.values())

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.isPossible([1, 2, 3, 3, 4, 5]) == True
        assert self.isPossible([1, 2, 3, 3, 4, 4, 5, 5]) == True
        assert self.isPossible([1, 2, 3, 4, 4, 5]) == False
