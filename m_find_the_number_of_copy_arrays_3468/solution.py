# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3468.Find%20the%20Number%20of%20Copy%20Arrays


class Solution:
    def countArrays(self, original: list[int], bounds: list[list[int]]) -> int:
        low = max(a - v for v, (a, b) in zip(original, bounds))
        high = min(b - v for v, (a, b) in zip(original, bounds))
        return max(0, high - low + 1)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countArrays([1, 2, 3, 4], [[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
        assert self.countArrays([1, 2, 3, 4], [[1, 10], [2, 9], [3, 8], [4, 7]]) == 4
        assert self.countArrays([1, 2, 1, 2], [[1, 1], [2, 3], [3, 3], [2, 3]]) == 0
