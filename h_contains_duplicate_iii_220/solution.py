class Solution:
    def containsNearbyAlmostDuplicate(
        self, nums: list[int], indexDiff: int, valueDiff: int
    ) -> bool:
        width = valueDiff + 1
        buckets = {}
        for i, x in enumerate(nums):
            key = x // width
            for b in (key - 1, key, key + 1):
                if b in buckets and abs(x - buckets[b]) <= valueDiff:
                    return True
            buckets[key] = x
            if i >= indexDiff:
                del buckets[nums[i - indexDiff] // width]
        return False

    def run(self):
        # Time Complexity: O(n expected)
        # Space Complexity: O(indexDiff)

        assert self.containsNearbyAlmostDuplicate([1, 2, 3, 1], 3, 0) == True
        assert self.containsNearbyAlmostDuplicate([1, 5, 9, 1, 5, 9], 2, 3) == False
        assert self.containsNearbyAlmostDuplicate([-2, 0], 1, 2) == True
