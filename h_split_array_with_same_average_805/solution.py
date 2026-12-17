class Solution:
    def splitArraySameAverage(self, nums: list[int]) -> bool:
        n = len(nums)
        total = sum(nums)
        # Center values so any valid group has sum zero.
        values = [x * n - total for x in nums]

        def sums(items: list[int]) -> set[int]:
            result = set()
            for x in items:
                result.update({y + x for y in result})
                result.add(x)
            return result

        left = sums(values[: n // 2])
        right = sums(values[n // 2 :])
        if n == 1:
            return False
        if 0 in left or 0 in right:
            return True
        # A proper solution or its complement omits the final element.
        return any(-x in left for x in sums(values[n // 2 : -1]))

    def run(self):
        # Time Complexity: O(2^(n*0.5))
        # Space Complexity: O(2^(n*0.5))

        assert self.splitArraySameAverage([1, 2, 3, 4]) == True
        assert self.splitArraySameAverage([3, 1]) == False
        assert self.splitArraySameAverage([0]) == False
        assert self.splitArraySameAverage([0, 0]) == True
