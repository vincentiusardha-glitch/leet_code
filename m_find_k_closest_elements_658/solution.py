# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0658.Find%20K%20Closest%20Elements


class Solution:
    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
        arr.sort(key=lambda v: abs(v - x))
        return sorted(arr[:k])

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.findClosestElements([1, 2, 3, 4, 5], 4, 3) == [1, 2, 3, 4]
        assert self.findClosestElements([1, 1, 2, 3, 4, 5], 4, -1) == [1, 1, 2, 3]
