# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3159.Find%20Occurrences%20of%20an%20Element%20in%20an%20Array


class Solution:
    def occurrencesOfElement(
        self, nums: list[int], queries: list[int], x: int
    ) -> list[int]:
        ids = [i for i, v in enumerate(nums) if v == x]
        return [ids[i - 1] if i - 1 < len(ids) else -1 for i in queries]

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(n+m)

        assert self.occurrencesOfElement([1, 3, 1, 7], [1, 3, 2, 4], 1) == [0, -1, 2, -1]
        assert self.occurrencesOfElement([1, 2, 3], [10], 5) == [-1]
