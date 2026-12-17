from heapq import merge


class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        def count(values: list[int]) -> int:
            if len(values) < 2:
                return 0
            mid = len(values) // 2
            left, right = values[:mid], values[mid:]
            result = count(left) + count(right)
            j = 0
            for x in left:
                while j < len(right) and x > 2 * right[j]:
                    j += 1
                result += j
            values[:] = merge(left, right)
            return result

        return count(nums.copy())

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.reversePairs([1, 3, 2, 3, 1]) == 2
        assert self.reversePairs([-5, -5]) == 1
        assert self.reversePairs([2, 4, 3, 5, 1]) == 3
        assert self.reversePairs([2, 1]) == 0
