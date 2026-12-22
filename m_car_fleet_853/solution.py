# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0853.Car%20Fleet


class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        idx = sorted(range(len(position)), key=lambda i: position[i])
        ans = pre = 0
        for i in idx[::-1]:
            t = (target - position[i]) / speed[i]
            if t > pre:
                ans += 1
                pre = t
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.carFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
        assert self.carFleet(10, [3], [3]) == 1
        assert self.carFleet(100, [0, 2, 4], [4, 2, 1]) == 1
