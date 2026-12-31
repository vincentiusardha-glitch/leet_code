# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4136.Minimum%20Operations%20to%20Make%20Array%20Palindromic


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        p = {}

        def find(x: int) -> int:
            if x not in p:
                p[x] = x
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        ans = 0
        n = len(nums)
        for i in range(n // 2):
            x, y = nums[i], nums[n - i - 1]
            if x != y:
                px, py = find(x), find(y)
                if px != py:
                    p[px] = py
                    ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minOperations([1, 2, 3, 3, 1, 4]) == 2
        assert self.minOperations([1, 2, 3, 4, 5]) == 2
        assert self.minOperations([3, 4, 3]) == 0
