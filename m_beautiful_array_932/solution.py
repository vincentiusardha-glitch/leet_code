# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0932.Beautiful%20Array


class Solution:
    def beautifulArray(self, n: int) -> list[int]:
        if n == 1:
            return [1]
        left = self.beautifulArray((n + 1) >> 1)
        right = self.beautifulArray(n >> 1)
        left = [x * 2 - 1 for x in left]
        right = [x * 2 for x in right]
        return left + right

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        a = self.beautifulArray(6)
        assert sorted(a) == list(range(1,7))
        assert all(a[i]+a[j] != 2*a[k] for i in range(6) for k in range(i+1,6) for j in range(k+1,6))
