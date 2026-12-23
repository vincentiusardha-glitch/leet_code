# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2161.Partition%20Array%20According%20to%20Given%20Pivot


class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        a, b, c = [], [], []
        for x in nums:
            if x < pivot:
                a.append(x)
            elif x == pivot:
                b.append(x)
            else:
                c.append(x)
        return a + b + c

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.pivotArray([9, 12, 5, 10, 14, 3, 10], 10) == [9, 5, 3, 10, 10, 12, 14]
        assert self.pivotArray([-3, 4, 3, 2], 2) == [-3, 2, 4, 3]
