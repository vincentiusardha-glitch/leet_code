# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3075.Maximize%20Happiness%20of%20Selected%20Children


class Solution:
    def maximumHappinessSum(self, happiness: list[int], k: int) -> int:
        happiness.sort(reverse=True)
        ans = 0
        for i, x in enumerate(happiness[:k]):
            x -= i
            ans += max(x, 0)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n)+k)
        # Space Complexity: O(log(n))

        assert self.maximumHappinessSum([1, 2, 3], 2) == 4
        assert self.maximumHappinessSum([1, 1, 1, 1], 2) == 1
        assert self.maximumHappinessSum([2, 3, 4, 5], 1) == 5
