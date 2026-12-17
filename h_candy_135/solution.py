class Solution:
    def candy(self, ratings: list[int]) -> int:
        counts = [1] * len(ratings)
        for i in range(1, len(ratings)):
            if ratings[i] > ratings[i - 1]:
                counts[i] = counts[i - 1] + 1
        for i in range(len(ratings) - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                counts[i] = max(counts[i], counts[i + 1] + 1)
        return sum(counts)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.candy([1, 0, 2]) == 5
        assert self.candy([1, 2, 2]) == 4
        assert self.candy([1, 2, 3, 2, 1]) == 9
