# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0377.Combination%20Sum%20IV


class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        f = [1] + [0] * target
        for i in range(1, target + 1):
            for x in nums:
                if i >= x:
                    f[i] += f[i - x]
        return f[target]

    def run(self):
        # Time Complexity: O(n*target)
        # Space Complexity: O(target)

        assert self.combinationSum4([1, 2, 3], 4) == 7
        assert self.combinationSum4([9], 3) == 0
