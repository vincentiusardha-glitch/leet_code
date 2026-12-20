# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0457.Circular%20Array%20Loop


class Solution:
    def circularArrayLoop(self, nums: list[int]) -> bool:
        n = len(nums)

        def next(i):
            return (i + nums[i] % n + n) % n

        for i in range(n):
            if nums[i] == 0:
                continue
            slow, fast = i, next(i)
            while nums[slow] * nums[fast] > 0 and nums[slow] * nums[next(fast)] > 0:
                if slow == fast:
                    if slow != next(slow):
                        return True
                    break
                slow, fast = next(slow), next(next(fast))
            j = i
            while nums[j] * nums[next(j)] > 0:
                nums[j] = 0
                j = next(j)
        return False

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.circularArrayLoop([2, -1, 1, 2, 2]) == True
        assert self.circularArrayLoop([-1, -2, -3, -4, -5, 6]) == False
        assert self.circularArrayLoop([1, -1, 5, 1, 4]) == True
