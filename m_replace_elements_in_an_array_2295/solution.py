# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2295.Replace%20Elements%20in%20an%20Array


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {x: i for i, x in enumerate(nums)}
        for x, y in operations:
            nums[d[x]] = y
            d[y] = d[x]
        return nums

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(n)

        assert self.arrayChange([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]]) == [3, 2, 7, 1]
        assert self.arrayChange([1, 2], [[1, 3], [2, 1], [3, 2]]) == [2, 1]
