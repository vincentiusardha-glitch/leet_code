# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1846.Maximum%20Element%20After%20Decreasing%20and%20Rearranging


class Solution:
    def maximumElementAfterDecrementingAndRearranging(self, arr: list[int]) -> int:
        arr.sort()
        arr[0] = 1
        for i in range(1, len(arr)):
            arr[i] = min(arr[i], arr[i - 1] + 1)
        return arr[-1]

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.maximumElementAfterDecrementingAndRearranging([2, 2, 1, 2, 1]) == 2
        assert self.maximumElementAfterDecrementingAndRearranging([100, 1, 1000]) == 3
        assert self.maximumElementAfterDecrementingAndRearranging([1, 2, 3, 4, 5]) == 5
