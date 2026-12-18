# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2459.Sort%20Array%20by%20Moving%20Items%20to%20Empty%20Space


class Solution:
    def sortArray(self, nums: list[int]) -> int:
        def f(nums, k):
            vis = [False] * n
            cnt = 0
            for i, v in enumerate(nums):
                if i == v or vis[i]:
                    continue
                cnt += 1
                j = i
                while not vis[j]:
                    vis[j] = True
                    cnt += 1
                    j = nums[j]
            return cnt - 2 * (nums[k] != k)

        n = len(nums)
        a = f(nums, 0)
        b = f([(v - 1 + n) % n for v in nums], n - 1)
        return min(a, b)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.sortArray([4, 2, 0, 3, 1]) == 3
        assert self.sortArray([1, 2, 3, 4, 0]) == 0
        assert self.sortArray([1, 0, 2, 4, 3]) == 2
