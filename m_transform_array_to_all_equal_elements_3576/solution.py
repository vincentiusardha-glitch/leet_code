# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3576.Transform%20Array%20to%20All%20Equal%20Elements


class Solution:
    def canMakeEqual(self, nums: list[int], k: int) -> bool:
        def check(target: int, k: int) -> bool:
            cnt, sign = 0, 1
            for i in range(len(nums) - 1):
                x = nums[i] * sign
                if x == target:
                    sign = 1
                else:
                    sign = -1
                    cnt += 1
            return cnt <= k and nums[-1] * sign == target

        return check(nums[0], k) or check(-nums[0], k)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.canMakeEqual([1, -1, 1, -1, 1], 3) == True
        assert self.canMakeEqual([-1, -1, -1, 1, 1, 1], 5) == False
