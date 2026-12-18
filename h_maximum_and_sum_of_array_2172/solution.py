# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2172.Maximum%20AND%20Sum%20of%20Array


class Solution:
    def maximumANDSum(self, nums: list[int], numSlots: int) -> int:
        n = len(nums)
        m = numSlots << 1
        f = [0] * (1 << m)
        for i in range(1 << m):
            cnt = i.bit_count()
            if cnt > n:
                continue
            for j in range(m):
                if i >> j & 1:
                    f[i] = max(f[i], f[i ^ (1 << j)] + (nums[cnt - 1] & (j // 2 + 1)))
        return max(f)

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(2^n)

        assert self.maximumANDSum([1, 2, 3, 4, 5, 6], 3) == 9
        assert self.maximumANDSum([1, 3, 10, 4, 7, 1], 9) == 24
