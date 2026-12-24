# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2333.Minimum%20Sum%20of%20Squared%20Difference


class Solution:
    def minSumSquareDiff(
        self, nums1: list[int], nums2: list[int], k1: int, k2: int
    ) -> int:
        k = k1 + k2
        s = mx = 0
        cnt = [0] * 100001
        for a, b in zip(nums1, nums2):
            v = abs(a - b)
            cnt[v] += 1
            s += v
            mx = max(mx, v)
        if s <= k:
            return 0
        for v in range(mx, 0, -1):
            if cnt[v] == 0:
                continue
            take = min(cnt[v], k)
            k -= take
            cnt[v] -= take
            cnt[v - 1] += take
            if k == 0:
                break
        return sum(v * v * cnt[v] for v in range(mx + 1))

    def run(self):
        # Time Complexity: O(n+M)
        # Space Complexity: O(M)

        assert self.minSumSquareDiff([1, 2, 3, 4], [2, 10, 20, 19], 0, 0) == 579
        assert self.minSumSquareDiff([1, 4, 10, 12], [5, 8, 6, 9], 1, 1) == 43
