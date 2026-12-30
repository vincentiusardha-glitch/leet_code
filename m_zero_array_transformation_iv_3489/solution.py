# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3489.Zero%20Array%20Transformation%20IV


class Solution:
    def minZeroArray(self, nums: list[int], queries: list[list[int]]) -> int:
        ans = 0
        for i, target in enumerate(nums):
            if not target:
                continue
            bits = 1
            for j, (l, r, x) in enumerate(queries, 1):
                if l <= i <= r:
                    bits |= bits << x
                    if bits >> target & 1:
                        ans = max(ans, j)
                        break
            else:
                return -1
        return ans

    def run(self):
        # Time Complexity: O(n*q^2)
        # Space Complexity: O(q)

        assert self.minZeroArray([2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]) == 2
        assert self.minZeroArray([4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]) == -1
        assert self.minZeroArray([1, 2, 3, 2, 1], [[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 4, 1]]) == 4
        assert self.minZeroArray([1, 2, 3, 2, 6], [[0, 1, 1], [0, 2, 1], [1, 4, 2], [4, 4, 4], [3, 4, 1], [4, 4, 5]]) == 4
