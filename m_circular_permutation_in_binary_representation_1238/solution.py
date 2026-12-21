# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1238.Circular%20Permutation%20in%20Binary%20Representation


class Solution:
    def circularPermutation(self, n: int, start: int) -> list[int]:
        g = [i ^ (i >> 1) for i in range(1 << n)]
        j = g.index(start)
        return g[j:] + g[:j]

    def run(self):
        # Time Complexity: O(2^n)
        # Space Complexity: O(2^n)

        a = self.circularPermutation(3,2)
        assert a[0] == 2 and sorted(a) == list(range(8))
        assert all((x ^ y).bit_count() == 1 for x,y in zip(a, a[1:]+a[:1]))
