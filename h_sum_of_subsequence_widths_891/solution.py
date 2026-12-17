class Solution:
    def sumSubseqWidths(self, nums: list[int]) -> int:
        a = sorted(nums)
        result = 0
        power = 1
        for x, y in zip(a, reversed(a)):
            result = (result + (x - y) * power) % 1000000007
            power = power * 2 % 1000000007
        return result

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.sumSubseqWidths([2, 1, 3]) == 6
        assert self.sumSubseqWidths([2]) == 0
        assert self.sumSubseqWidths([1, 1, 2]) == 3
