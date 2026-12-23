# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1865.Finding%20Pairs%20With%20a%20Certain%20Sum
from collections import Counter


class FindSumPairs:
    def __init__(self, nums1: list[int], nums2: list[int]):
        self.cnt = Counter(nums2)
        self.nums1 = nums1
        self.nums2 = nums2

    def add(self, index: int, val: int) -> None:
        self.cnt[self.nums2[index]] -= 1
        self.nums2[index] += val
        self.cnt[self.nums2[index]] += 1

    def count(self, tot: int) -> int:
        return sum(self.cnt[tot - x] for x in self.nums1)


class Solution:

    def run(self):
        # Time Complexity: O(1) per add, O(n) per count)
        # Space Complexity: O(m)

        obj = FindSumPairs([1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4])
        assert obj.count(7) == 8
        obj.add(3, 2)
        assert obj.count(8) == 2
        assert obj.count(4) == 1
        obj.add(0, 1)
        obj.add(1, 1)
        assert obj.count(7) == 11
