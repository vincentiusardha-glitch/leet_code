# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2136.Earliest%20Possible%20Day%20of%20Full%20Bloom


class Solution:
    def earliestFullBloom(self, plantTime: list[int], growTime: list[int]) -> int:
        ans = t = 0
        for pt, gt in sorted(zip(plantTime, growTime), key=lambda x: -x[1]):
            t += pt
            ans = max(ans, t + gt)
        return ans

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.earliestFullBloom([1, 4, 3], [2, 3, 1]) == 9
        assert self.earliestFullBloom([1, 2, 3, 2], [2, 1, 2, 1]) == 9
        assert self.earliestFullBloom([1], [1]) == 2
