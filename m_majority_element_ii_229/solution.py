# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0229.Majority%20Element%20II


class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n1 = n2 = 0
        m1, m2 = 0, 1
        for m in nums:
            if m == m1:
                n1 += 1
            elif m == m2:
                n2 += 1
            elif n1 == 0:
                m1, n1 = m, 1
            elif n2 == 0:
                m2, n2 = m, 1
            else:
                n1, n2 = n1 - 1, n2 - 1
        return [m for m in [m1, m2] if nums.count(m) > len(nums) // 3]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert sorted(self.majorityElement([3, 2, 3])) == sorted([3])
        assert sorted(self.majorityElement([1])) == sorted([1])
        assert sorted(self.majorityElement([1, 2])) == sorted([1, 2])
