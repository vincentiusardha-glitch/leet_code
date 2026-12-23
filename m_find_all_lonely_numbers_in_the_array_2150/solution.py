# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2150.Find%20All%20Lonely%20Numbers%20in%20the%20Array
from collections import Counter


class Solution:
    def findLonely(self, nums: list[int]) -> list[int]:
        cnt = Counter(nums)
        return [
            x for x, v in cnt.items() if v == 1 and cnt[x - 1] == 0 and cnt[x + 1] == 0
        ]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findLonely([10, 6, 5, 8]) == [10, 8]
        assert self.findLonely([1, 3, 5, 3]) == [1, 5]
