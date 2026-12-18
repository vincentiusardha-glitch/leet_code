# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1998.GCD%20Sort%20of%20an%20Array
from collections import defaultdict


class Solution:
    def gcdSort(self, nums: list[int]) -> bool:
        n = 10**5 + 10
        p = list(range(n))
        f = defaultdict(list)
        mx = max(nums)
        for i in range(2, mx + 1):
            if f[i]:
                continue
            for j in range(i, mx + 1, i):
                f[j].append(i)

        def find(x):
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        for i in nums:
            for j in f[i]:
                p[find(i)] = find(j)

        s = sorted(nums)
        for i, num in enumerate(nums):
            if s[i] != num and find(num) != find(s[i]):
                return False
        return True

    def run(self):
        # Time Complexity: O(n*sqrt(V))
        # Space Complexity: O(n+V)

        assert self.gcdSort([7, 21, 3]) is True
        assert self.gcdSort([5, 2, 6, 2]) is False
        assert self.gcdSort([10, 5, 9, 3, 15]) is True
