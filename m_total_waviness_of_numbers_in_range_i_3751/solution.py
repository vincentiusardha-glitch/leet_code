# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3751.Total%20Waviness%20of%20Numbers%20in%20Range%20I


class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        def f(x: int) -> int:
            nums = []
            while x:
                nums.append(x % 10)
                x //= 10
            m = len(nums)
            if m < 3:
                return 0
            s = 0
            for i in range(1, m - 1):
                if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
                    s += 1
                elif nums[i] < nums[i - 1] and nums[i] < nums[i + 1]:
                    s += 1
            return s

        return sum(f(x) for x in range(num1, num2 + 1))

    def run(self):
        # Time Complexity: O((num2-num1+1)log(n)um2)
        # Space Complexity: O(log(n)um2)

        assert self.totalWaviness(120, 130) == 3
        assert self.totalWaviness(198, 202) == 3
        assert self.totalWaviness(4848, 4848) == 2
