# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4093.Maximize%20Sum%20After%20At%20Most%20K%20Digit%20Rearrangements


class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        def f(x: int) -> int:
            cnt = [0] * 10
            while x:
                x, v = divmod(x, 10)
                cnt[v] += 1
            y = 0
            for i in range(9, -1, -1):
                for _ in range(cnt[i]):
                    y = y * 10 + i
            return y

        n = len(nums)
        t = [f(x) for x in nums]
        ids = list(range(n))
        ids.sort(key=lambda i: t[i] - nums[i], reverse=True)
        return sum(t[ids[i]] if i < k else nums[ids[i]] for i in range(n))

    def run(self):
        # Time Complexity: O(n·(d+log(n)))
        # Space Complexity: O(n)

        assert self.maximizeSum([123, 45], 1) == 366
        assert self.maximizeSum([102, 90, 14], 2) == 341
