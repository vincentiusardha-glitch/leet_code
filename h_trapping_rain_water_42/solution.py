class Solution:
    def trap(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        low = high = water = 0
        while left <= right:
            if height[left] <= height[right]:
                low = max(low, height[left])
                water += low - height[left]
                left += 1
            else:
                high = max(high, height[right])
                water += high - height[right]
                right -= 1
        return water

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.trap([2, 0, 2]) == 2
        assert self.trap([1, 2, 3]) == 0
        assert self.trap([4, 2, 0, 3, 2, 5]) == 9
