# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2122.Recover%20the%20Original%20Array


class Solution:
    def recoverArray(self, nums: list[int]) -> list[int]:
        nums.sort()
        n = len(nums)
        for i in range(1, n):
            d = nums[i] - nums[0]
            if d == 0 or d % 2 == 1:
                continue
            vis = [False] * n
            vis[i] = True
            ans = [(nums[0] + nums[i]) >> 1]
            l, r = 1, i + 1
            while r < n:
                while l < n and vis[l]:
                    l += 1
                while r < n and nums[r] - nums[l] < d:
                    r += 1
                if r == n or nums[r] - nums[l] > d:
                    break
                vis[r] = True
                ans.append((nums[l] + nums[r]) >> 1)
                l, r = l + 1, r + 1
            if len(ans) == (n >> 1):
                return ans
        return []

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.recoverArray([2, 10, 6, 4, 8, 12]) == [3, 7, 11]
        assert self.recoverArray([1, 1, 3, 3]) == [2, 2]
        assert self.recoverArray([5, 435]) == [220]
