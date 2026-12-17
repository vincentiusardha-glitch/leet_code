class Solution:
    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
        states = minutesToTest // minutesToDie + 1
        capacity = 1
        pigs = 0
        while capacity < buckets:
            capacity *= states
            pigs += 1
        return pigs

    def run(self):
        # Time Complexity: O(log buckets)
        # Space Complexity: O(1)

        assert self.poorPigs(9, 15, 30) == 2
        assert self.poorPigs(1, 15, 15) == 0
        assert self.poorPigs(1000, 15, 60) == 5
