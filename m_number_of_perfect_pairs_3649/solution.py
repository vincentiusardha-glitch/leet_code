# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3649.Number%20of%20Perfect%20Pairs


class Solution:
    def perfectPairs(self, nums: list[int]) -> int:
        values = sorted(map(abs, nums))
        ans = left = 0
        for i, x in enumerate(values):
            while 2 * values[left] < x:
                left += 1
            ans += i - left
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.perfectPairs([0, 1, 2, 3]) == 2
        assert self.perfectPairs([-3, 2, -1, 4]) == 4
        assert self.perfectPairs([1, 10, 100, 1000]) == 0
