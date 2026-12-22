# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0967.Numbers%20With%20Same%20Consecutive%20Differences


class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> list[int]:
        def dfs(x: int):
            if x >= boundary:
                ans.append(x)
                return
            last = x % 10
            if last + k <= 9:
                dfs(x * 10 + last + k)
            if last - k >= 0 and k != 0:
                dfs(x * 10 + last - k)

        ans = []
        boundary = 10 ** (n - 1)
        for i in range(1, 10):
            dfs(i)
        return ans

    def run(self):
        # Time Complexity: O(2^n)
        # Space Complexity: O(2^n)

        assert sorted(self.numsSameConsecDiff(3, 7)) == sorted([181, 292, 707, 818, 929])
        assert sorted(self.numsSameConsecDiff(2, 1)) == sorted([10, 12, 21, 23, 32, 34, 43, 45, 54, 56, 65, 67, 76, 78, 87, 89, 98])
