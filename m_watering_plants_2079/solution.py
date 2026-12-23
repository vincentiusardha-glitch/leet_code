# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2079.Watering%20Plants


class Solution:
    def wateringPlants(self, plants: list[int], capacity: int) -> int:
        ans, water = 0, capacity
        for i, p in enumerate(plants):
            if water >= p:
                water -= p
                ans += 1
            else:
                water = capacity - p
                ans += i * 2 + 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.wateringPlants([2, 2, 3, 3], 5) == 14
        assert self.wateringPlants([1, 1, 1, 4, 2, 3], 4) == 30
        assert self.wateringPlants([7, 7, 7, 7, 7, 7, 7], 8) == 49
