# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3002.Maximum%20Size%20of%20a%20Set%20After%20Removals


class Solution:
    def maximumSetSize(self, nums1: list[int], nums2: list[int]) -> int:
        s1 = set(nums1)
        s2 = set(nums2)
        n = len(nums1)
        a = min(len(s1 - s2), n // 2)
        b = min(len(s2 - s1), n // 2)
        return min(a + b + len(s1 & s2), n)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumSetSize([1, 2, 1, 2], [1, 1, 1, 1]) == 2
        assert self.maximumSetSize([1, 2, 3, 4, 5, 6], [2, 3, 2, 3, 2, 3]) == 5
        assert self.maximumSetSize([1, 1, 2, 2, 3, 3], [4, 4, 5, 5, 6, 6]) == 6
