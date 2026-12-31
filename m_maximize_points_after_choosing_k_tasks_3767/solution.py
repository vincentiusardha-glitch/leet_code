# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3767.Maximize%20Points%20After%20Choosing%20K%20Tasks


class Solution:
    def maxPoints(self, technique1: list[int], technique2: list[int], k: int) -> int:
        n = len(technique1)
        idx = sorted(range(n), key=lambda i: -(technique1[i] - technique2[i]))
        ans = sum(technique2)
        for i in idx[:k]:
            ans -= technique2[i]
            ans += technique1[i]
        for i in idx[k:]:
            if technique1[i] >= technique2[i]:
                ans -= technique2[i]
                ans += technique1[i]
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maxPoints([5, 2, 10], [10, 3, 8], 2) == 22
        assert self.maxPoints([10, 20, 30], [5, 15, 25], 2) == 60
        assert self.maxPoints([1, 2, 3], [4, 5, 6], 0) == 15
