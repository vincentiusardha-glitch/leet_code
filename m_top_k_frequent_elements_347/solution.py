# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0347.Top%20K%20Frequent%20Elements
from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        cnt = Counter(nums)
        return [x for x, _ in cnt.most_common(k)]

    def run(self):
        # Time Complexity: O(n log(k+1))
        # Space Complexity: O(n)

        assert sorted(self.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == sorted([1, 2])
        assert sorted(self.topKFrequent([1], 1)) == sorted([1])
        assert sorted(self.topKFrequent([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2)) == sorted([1, 2])
