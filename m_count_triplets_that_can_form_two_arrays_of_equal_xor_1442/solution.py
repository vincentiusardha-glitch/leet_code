# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1442.Count%20Triplets%20That%20Can%20Form%20Two%20Arrays%20of%20Equal%20XOR


class Solution:
    def countTriplets(self, arr: list[int]) -> int:
        ans, n = 0, len(arr)
        for i, x in enumerate(arr):
            s = x
            for k in range(i + 1, n):
                s ^= arr[k]
                if s == 0:
                    ans += k - i
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(1)

        assert self.countTriplets([2, 3, 1, 6, 7]) == 4
        assert self.countTriplets([1, 1, 1, 1, 1]) == 10
