# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0167.Two%20Sum%20II%20-%20Input%20Array%20Is%20Sorted
from bisect import bisect_left


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n = len(numbers)
        for i in range(n - 1):
            x = target - numbers[i]
            j = bisect_left(numbers, x, lo=i + 1)
            if j < n and numbers[j] == x:
                return [i + 1, j + 1]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.twoSum([2, 7, 11, 15], 9) == [1, 2]
        assert self.twoSum([2, 3, 4], 6) == [1, 3]
        assert self.twoSum([-1, 0], -1) == [1, 2]
