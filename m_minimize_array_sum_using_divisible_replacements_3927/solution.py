# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3927.Minimize%20Array%20Sum%20Using%20Divisible%20Replacements


class Solution:
    def minArraySum(self, nums: list[int]) -> int:
        limit = max(nums)
        best = list(range(limit + 1))
        present = set(nums)
        for d in range(1, limit + 1):
            if d in present and best[d] == d:
                for x in range(d, limit + 1, d):
                    best[x] = min(best[x], d)
        return sum(best[x] for x in nums)

    def run(self):
        # Time Complexity: O(n+q)
        # Space Complexity: O(n+q)

        assert self.minArraySum([3, 6, 2]) == 7
        assert self.minArraySum([4, 2, 8, 3]) == 9
        assert self.minArraySum([7, 5, 9]) == 21
