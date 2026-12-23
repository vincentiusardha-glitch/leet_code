# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1996.The%20Number%20of%20Weak%20Characters%20in%20the%20Game


class Solution:
    def numberOfWeakCharacters(self, properties: list[list[int]]) -> int:
        properties.sort(key=lambda x: (-x[0], x[1]))
        ans = mx = 0
        for _, x in properties:
            ans += x < mx
            mx = max(mx, x)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.numberOfWeakCharacters([[5, 5], [6, 3], [3, 6]]) == 0
        assert self.numberOfWeakCharacters([[2, 2], [3, 3]]) == 1
        assert self.numberOfWeakCharacters([[1, 5], [10, 4], [4, 3]]) == 1
