# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4118.Minimum%20Operations%20to%20Make%20Mountain%20Array%20I


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 3:
            return -1
        limit = max(nums) + n
        impossible = 10**9

        def extend(prev: list[int], x: int) -> list[int]:
            # Cost for an increasing sequence whose last value is at most h.
            row = [impossible] * (limit + 1)
            for h in range(1, limit + 1):
                row[h] = min(row[h - 1], prev[h - 1] + abs(h - x))
            return row

        left = [[0] * (limit + 1)]
        for x in nums[:-2]:
            left.append(extend(left[-1], x))
        right = [0] * (limit + 1)
        best = impossible
        for i in range(n - 2, 0, -1):
            right = extend(right, nums[i + 1])
            for h in range(2, limit + 1):
                best = min(best, left[i][h - 1] + right[h - 1] + abs(nums[i] - h))
        return best

    def run(self):
        # Time Complexity: O(n·(M+n))
        # Space Complexity: O(n·(M+n))

        assert self.minOperations([2, 2, 3]) == 2
        assert self.minOperations([9, 4, 9]) == 6
        assert self.minOperations([5, 7, 7, 4]) == 1
        assert self.minOperations([1, 2]) == -1
