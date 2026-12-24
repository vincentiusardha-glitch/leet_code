# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2826.Sorting%20Three%20Groups


class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        f = [0] * 3
        for x in nums:
            g = [0] * 3
            if x == 1:
                g[0] = f[0]
                g[1] = min(f[:2]) + 1
                g[2] = min(f) + 1
            elif x == 2:
                g[0] = f[0] + 1
                g[1] = min(f[:2])
                g[2] = min(f) + 1
            else:
                g[0] = f[0] + 1
                g[1] = min(f[:2]) + 1
                g[2] = min(f)
            f = g
        return min(f)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumOperations([2, 1, 3, 2, 1]) == 3
        assert self.minimumOperations([1, 3, 2, 1, 3, 3]) == 2
        assert self.minimumOperations([2, 2, 2, 2, 3, 3]) == 0
