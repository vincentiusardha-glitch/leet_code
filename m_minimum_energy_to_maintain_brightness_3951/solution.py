# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3951.Minimum%20Energy%20to%20Maintain%20Brightness


class Solution:
    def minEnergy(self, n: int, brightness: int, intervals: list[list[int]]) -> int:
        intervals.sort()
        merged = [intervals[0]]
        for x in intervals[1:]:
            if merged[-1][1] < x[0]:
                merged.append(x)
            else:
                merged[-1][1] = max(merged[-1][1], x[1])
        ans = 0
        for start, end in merged:
            m = end - start + 1
            ans += (brightness + 2) // 3 * m
        return ans

    def run(self):
        # Time Complexity: O(n·log(n))
        # Space Complexity: O(n)

        assert self.minEnergy(5, 5, [[6, 12]]) == 14
        assert self.minEnergy(2, 1, [[0, 0], [2, 2]]) == 2
        assert self.minEnergy(4, 2, [[1, 3], [2, 4]]) == 4
