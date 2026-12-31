# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3514.Number%20of%20Unique%20XOR%20Triplets%20II


class Solution:
    def uniqueXorTriplets(self, nums: list[int]) -> int:
        mx = max(nums) << 1
        st = [False] * mx
        for a in nums:
            for b in nums:
                st[a ^ b] = True
        s = [0] * mx
        for ab in range(mx):
            if st[ab]:
                for c in nums:
                    s[ab ^ c] = 1
        return sum(s)

    def run(self):
        # Time Complexity: O(n^2+M*n)
        # Space Complexity: O(M)

        assert self.uniqueXorTriplets([1, 3]) == 2
        assert self.uniqueXorTriplets([6, 7, 8, 9]) == 4
