# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3779.Minimum%20Number%20of%20Operations%20to%20Have%20Distinct%20Elements


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        st = set()
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] in st:
                return i // 3 + 1
            st.add(nums[i])
        return 0

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minOperations([3, 8, 3, 6, 5, 8]) == 1
        assert self.minOperations([2, 2]) == 1
        assert self.minOperations([4, 3, 5, 1, 2]) == 0
