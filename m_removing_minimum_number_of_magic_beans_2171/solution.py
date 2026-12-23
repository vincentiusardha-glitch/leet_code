# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2171.Removing%20Minimum%20Number%20of%20Magic%20Beans


class Solution:
    def minimumRemoval(self, beans: list[int]) -> int:
        beans.sort()
        s, n = sum(beans), len(beans)
        return min(s - x * (n - i) for i, x in enumerate(beans))

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.minimumRemoval([4, 1, 6, 5]) == 4
        assert self.minimumRemoval([2, 10, 3, 2]) == 7
