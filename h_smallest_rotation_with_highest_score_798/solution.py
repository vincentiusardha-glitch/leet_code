class Solution:
    def bestRotation(self, nums: list[int]) -> int:
        n = len(nums)
        # Each step wraps one element to the last index and loses threshold crossings.
        change = [1] * n
        for i, x in enumerate(nums):
            change[(i - x + 1) % n] -= 1
        best = score = answer = 0
        for k in range(1, n):
            score += change[k]
            if score > best:
                answer, best = k, score
        return answer

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.bestRotation([2, 3, 1, 4, 0]) == 3
        assert self.bestRotation([0, 0]) == 0
        assert self.bestRotation([1, 3, 0, 2, 4]) == 0
