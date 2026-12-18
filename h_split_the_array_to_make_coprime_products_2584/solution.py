# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2584.Split%20the%20Array%20to%20Make%20Coprime%20Products


class Solution:
    def findValidSplit(self, nums: list[int]) -> int:
        first = {}
        n = len(nums)
        last = list(range(n))
        for i, x in enumerate(nums):
            j = 2
            while j <= x // j:
                if x % j == 0:
                    if j in first:
                        last[first[j]] = i
                    else:
                        first[j] = i
                    while x % j == 0:
                        x //= j
                j += 1
            if x > 1:
                if x in first:
                    last[first[x]] = i
                else:
                    first[x] = i
        mx = last[0]
        for i, x in enumerate(last):
            if mx < i:
                return mx
            mx = max(mx, x)
        return -1

    def run(self):
        # Time Complexity: O(n*sqrt(V))
        # Space Complexity: O(n+V)

        assert self.findValidSplit([4, 7, 8, 15, 3, 5]) == 2
        assert self.findValidSplit([4, 7, 15, 8, 3, 5]) == -1
