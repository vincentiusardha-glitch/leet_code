# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1524.Number%20of%20Sub-arrays%20With%20Odd%20Sum


class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        cnt = [1, 0]
        ans = s = 0
        mod = 10**9 + 7
        for x in arr:
            s = (s + x) % 2
            ans = (ans + cnt[s ^ 1]) % mod
            cnt[s] += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.numOfSubarrays([1, 3, 5]) == 4
        assert self.numOfSubarrays([2, 4, 6]) == 0
        assert self.numOfSubarrays([1, 2, 3, 4, 5, 6, 7]) == 16
