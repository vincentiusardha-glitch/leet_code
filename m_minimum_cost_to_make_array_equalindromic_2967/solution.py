# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2967.Minimum%20Cost%20to%20Make%20Array%20Equalindromic
from bisect import bisect_left


ps = []
for i in range(1, 10**5 + 1):
    s = str(i)
    t1 = s[::-1]
    t2 = s[:-1][::-1]
    ps.append(int(s + t1))
    ps.append(int(s + t2))
ps.sort()


class Solution:
    def minimumCost(self, nums: list[int]) -> int:
        def f(x: int) -> int:
            return sum(abs(v - x) for v in nums)

        nums.sort()
        i = bisect_left(ps, nums[len(nums) // 2])
        return min(f(ps[j]) for j in range(i - 1, i + 2) if 0 <= j < len(ps))

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(M)

        assert self.minimumCost([1, 2, 3, 4, 5]) == 6
        assert self.minimumCost([10, 12, 13, 14, 15]) == 11
        assert self.minimumCost([22, 33, 22, 33, 22]) == 22
