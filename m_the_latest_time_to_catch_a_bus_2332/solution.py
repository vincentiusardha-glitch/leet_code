# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2332.The%20Latest%20Time%20to%20Catch%20a%20Bus


class Solution:
    def latestTimeCatchTheBus(
        self, buses: list[int], passengers: list[int], capacity: int
    ) -> int:
        buses.sort()
        passengers.sort()
        j = 0
        for t in buses:
            c = capacity
            while c and j < len(passengers) and passengers[j] <= t:
                c, j = c - 1, j + 1
        j -= 1
        ans = buses[-1] if c else passengers[j]
        while ~j and passengers[j] == ans:
            ans, j = ans - 1, j - 1
        return ans

    def run(self):
        # Time Complexity: O(nlog(n)+mlog(m))
        # Space Complexity: O(log(n)+log(m))

        assert self.latestTimeCatchTheBus([10, 20], [2, 17, 18, 19], 2) == 16
        assert self.latestTimeCatchTheBus([20, 30, 10], [19, 13, 26, 4, 25, 11, 21], 2) == 20
