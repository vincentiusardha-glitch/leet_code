# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1521.Find%20a%20Value%20of%20a%20Mysterious%20Function%20Closest%20to%20Target


class Solution:
    def closestToTarget(self, arr: list[int], target: int) -> int:
        ans = abs(arr[0] - target)
        s = {arr[0]}
        for x in arr:
            s = {x & y for y in s} | {x}
            ans = min(ans, min(abs(y - target) for y in s))
        return ans

    def run(self):
        # Time Complexity: O(n* log V)
        # Space Complexity: O(n* log V)

        assert self.closestToTarget([9, 12, 3, 7, 15], 5) == 2
        assert self.closestToTarget([1000000, 1000000, 1000000], 1) == 999999
        assert self.closestToTarget([1, 2, 4, 8, 16], 0) == 0
