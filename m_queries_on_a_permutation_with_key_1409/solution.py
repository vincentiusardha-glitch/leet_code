# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1409.Queries%20on%20a%20Permutation%20With%20Key


class Solution:
    def processQueries(self, queries: list[int], m: int) -> list[int]:
        p = list(range(1, m + 1))
        ans = []
        for v in queries:
            j = p.index(v)
            ans.append(j)
            p.pop(j)
            p.insert(0, v)
        return ans

    def run(self):
        # Time Complexity: O(m^2)
        # Space Complexity: O(m)

        assert self.processQueries([3, 1, 2, 1], 5) == [2, 1, 2, 1]
        assert self.processQueries([4, 1, 2, 2], 4) == [3, 1, 2, 0]
        assert self.processQueries([7, 5, 5, 8, 3], 8) == [6, 5, 0, 7, 5]
