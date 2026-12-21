# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1276.Number%20of%20Burgers%20with%20No%20Waste%20of%20Ingredients


class Solution:
    def numOfBurgers(self, tomatoSlices: int, cheeseSlices: int) -> list[int]:
        k = 4 * cheeseSlices - tomatoSlices
        y = k // 2
        x = cheeseSlices - y
        return [] if k % 2 or y < 0 or x < 0 else [x, y]

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.numOfBurgers(16, 7) == [1, 6]
        assert self.numOfBurgers(17, 4) == []
        assert self.numOfBurgers(4, 17) == []
