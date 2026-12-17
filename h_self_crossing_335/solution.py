class Solution:
    def isSelfCrossing(self, distance: list[int]) -> bool:
        d = distance
        for i in range(3, len(d)):
            # Only segments three, four or five steps back can be the first contact.
            if d[i] >= d[i - 2] and d[i - 1] <= d[i - 3]:
                return True
            if i >= 4 and d[i - 1] == d[i - 3] and d[i] + d[i - 4] >= d[i - 2]:
                return True
            if (
                i >= 5
                and d[i - 2] >= d[i - 4]
                and d[i] + d[i - 4] >= d[i - 2]
                and d[i - 1] <= d[i - 3] <= d[i - 1] + d[i - 5]
            ):
                return True
        return False

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.isSelfCrossing([2, 1, 1, 2]) == True
        assert self.isSelfCrossing([1, 2, 3, 4]) == False
        assert self.isSelfCrossing([1, 1, 1, 1]) == True
        assert self.isSelfCrossing([1, 1, 2, 1, 1]) == True
        assert self.isSelfCrossing([1, 1, 2, 2, 1, 1]) == True
