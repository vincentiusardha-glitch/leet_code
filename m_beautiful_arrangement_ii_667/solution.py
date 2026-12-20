# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0667.Beautiful%20Arrangement%20II


class Solution:
    def constructArray(self, n: int, k: int) -> list[int]:
        l, r = 1, n
        ans = []
        for i in range(k):
            if i % 2 == 0:
                ans.append(l)
                l += 1
            else:
                ans.append(r)
                r -= 1
        for i in range(k, n):
            if k % 2 == 0:
                ans.append(r)
                r -= 1
            else:
                ans.append(l)
                l += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        nums = self.constructArray(5,3)
        assert sorted(nums) == [1,2,3,4,5]
        assert len({abs(a-b) for a,b in zip(nums,nums[1:])}) == 3
