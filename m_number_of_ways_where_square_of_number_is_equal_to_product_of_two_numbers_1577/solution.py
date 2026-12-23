# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1577.Number%20of%20Ways%20Where%20Square%20of%20Number%20Is%20Equal%20to%20Product%20of%20Two%20Numbers
from collections import Counter


class Solution:
    def numTriplets(self, nums1: list[int], nums2: list[int]) -> int:
        def count(nums: list[int]) -> Counter:
            cnt = Counter()
            for j in range(len(nums)):
                for k in range(j + 1, len(nums)):
                    cnt[nums[j] * nums[k]] += 1
            return cnt

        def cal(nums: list[int], cnt: Counter) -> int:
            return sum(cnt[x * x] for x in nums)

        cnt1 = count(nums1)
        cnt2 = count(nums2)
        return cal(nums1, cnt2) + cal(nums2, cnt1)

    def run(self):
        # Time Complexity: O(m^2+n^2+m+n)
        # Space Complexity: O(m^2+n^2)

        assert self.numTriplets([7, 4], [5, 2, 8, 9]) == 1
        assert self.numTriplets([1, 1], [1, 1, 1]) == 9
        assert self.numTriplets([7, 7, 8, 3], [1, 2, 9, 7]) == 2
