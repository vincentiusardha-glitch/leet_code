class Solution:
    def kEmptySlots(self, bulbs: list[int], k: int) -> int:
        days = [0] * len(bulbs)
        for day, pos in enumerate(bulbs, 1):
            days[pos - 1] = day
        best = len(days) + 1
        left = 0
        while left + k + 1 < len(days):
            right = left + k + 1
            ready = max(days[left], days[right])
            for i in range(left + 1, right):
                if days[i] < ready:
                    left = i
                    break
            else:
                best = min(best, ready)
                left = right
        return best if best <= len(days) else -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.kEmptySlots([1, 3, 2], 1) == 2
        assert self.kEmptySlots([1, 2, 3], 1) == -1
        assert self.kEmptySlots([2, 1], 0) == 2
