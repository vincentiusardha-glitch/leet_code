# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2442.Count%20Number%20of%20Distinct%20Integers%20After%20Reverse%20Operations


class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        s = set(nums)
        for x in nums:
            y = int(str(x)[::-1])
            s.add(y)
        return len(s)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countDistinctIntegers([1, 13, 10, 12, 31]) == 6
        assert self.countDistinctIntegers([2, 2, 2]) == 1
