# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2943.Maximize%20Area%20of%20Square%20Hole%20in%20Grid


class Solution:
    def maximizeSquareHoleArea(
        self, n: int, m: int, hBars: list[int], vBars: list[int]
    ) -> int:
        def f(nums: list[int]) -> int:
            nums.sort()
            ans = cnt = 1
            for i in range(1, len(nums)):
                if nums[i] == nums[i - 1] + 1:
                    cnt += 1
                    ans = max(ans, cnt)
                else:
                    cnt = 1
            return ans + 1

        return min(f(hBars), f(vBars)) ** 2

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maximizeSquareHoleArea(2, 1, [2, 3], [2]) == 4
        assert self.maximizeSquareHoleArea(1, 1, [2], [2]) == 4
        assert self.maximizeSquareHoleArea(2, 3, [2, 3], [2, 4]) == 4
