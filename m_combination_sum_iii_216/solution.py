# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0216.Combination%20Sum%20III


class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        def dfs(i: int, s: int):
            if s == 0:
                if len(t) == k:
                    ans.append(t[:])
                return
            if i > 9 or i > s or len(t) >= k:
                return
            t.append(i)
            dfs(i + 1, s - i)
            t.pop()
            dfs(i + 1, s)

        ans = []
        t = []
        dfs(1, n)
        return ans

    def run(self):
        # Time Complexity: O(2^9)
        # Space Complexity: O(2^9)

        assert sorted(self.combinationSum3(3, 7)) == sorted([[1, 2, 4]])
        assert sorted(self.combinationSum3(3, 9)) == sorted([[1, 2, 6], [1, 3, 5], [2, 3, 4]])
        assert sorted(self.combinationSum3(4, 1)) == sorted([])
