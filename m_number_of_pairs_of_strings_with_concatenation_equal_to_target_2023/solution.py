# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2023.Number%20of%20Pairs%20of%20Strings%20With%20Concatenation%20Equal%20to%20Target


class Solution:
    def numOfPairs(self, nums: list[str], target: str) -> int:
        n = len(nums)
        return sum(
            i != j and nums[i] + nums[j] == target for i in range(n) for j in range(n)
        )

    def run(self):
        # Time Complexity: O(n^2m)
        # Space Complexity: O(1)

        assert self.numOfPairs(['777', '7', '77', '77'], '7777') == 4
        assert self.numOfPairs(['123', '4', '12', '34'], '1234') == 2
        assert self.numOfPairs(['1', '1', '1'], '11') == 6
