# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4031.Find%20All%20Numbers%20Disappeared%20in%20an%20Array%20II


class Solution:
    def findDisappearedNumbers(
        self, nums: list[int], lower: int, upper: int
    ) -> list[list[int]]:
        ans = []
        prev = lower - 1
        for x in sorted(set(nums)):
            if x < lower:
                continue
            if x > upper:
                break
            if x - prev > 1:
                ans.append([prev + 1, x - 1])
            prev = x
        if prev < upper:
            ans.append([prev + 1, upper])
        return ans

    def run(self):
        # Time Complexity: O(n·log(n))
        # Space Complexity: O(n)

        assert self.findDisappearedNumbers([3, 9, 7], 1, 12) == [[1, 2], [4, 6], [8, 8], [10, 12]]
        assert self.findDisappearedNumbers([1, 1], 5, 7) == [[5, 7]]
        assert self.findDisappearedNumbers([2, 3, 5], 2, 3) == []
