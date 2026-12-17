from collections import Counter, defaultdict, deque


class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        def at_most(limit: int) -> int:
            freq = Counter()
            left = total = 0
            for right, x in enumerate(nums):
                freq[x] += 1
                while len(freq) > limit:
                    y = nums[left]
                    freq[y] -= 1
                    if not freq[y]:
                        del freq[y]
                    left += 1
                total += right - left + 1
            return total

        return at_most(k) - at_most(k - 1)

    def run(self):
        # Time Complexity: O(n expected)
        # Space Complexity: O(k)

        assert self.subarraysWithKDistinct([1, 2, 1, 2, 3], 2) == 7
        assert self.subarraysWithKDistinct([1, 2, 1, 3, 4], 3) == 3
        assert self.subarraysWithKDistinct([1, 1, 1], 1) == 6
