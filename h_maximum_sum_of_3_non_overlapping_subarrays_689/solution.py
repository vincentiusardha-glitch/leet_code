from itertools import accumulate


class Solution:
    def maxSumOfThreeSubarrays(self, nums: list[int], k: int) -> list[int]:
        prefix = list(accumulate(nums, initial=0))
        sums = [prefix[i + k] - prefix[i] for i in range(len(nums) - k + 1)]
        right = [0] * len(sums)
        best = len(sums) - 1
        for i in reversed(range(len(sums))):
            if sums[i] >= sums[best]:
                best = i
            right[i] = best
        left = 0
        score = -1
        answer = []
        for i in range(k, len(sums) - k):
            if sums[i - k] > sums[left]:
                left = i - k
            j = right[i + k]
            total = sums[left] + sums[i] + sums[j]
            if total > score:
                score = total
                answer = [left, i, j]
        return answer

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxSumOfThreeSubarrays([1, 2, 1, 2, 6, 7, 5, 1], 2) == [0, 3, 5]
        assert self.maxSumOfThreeSubarrays([1, 1, 1, 1], 1) == [0, 1, 2]
