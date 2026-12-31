# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4054.Count%20Shadow%20Pairs%20I


class Solution:
    def shadowPairs(self, nums: list[int]) -> int:
        stack = []
        pairs = 0
        for i in range(len(nums) - 1, -1, -1):
            while stack and nums[stack[-1][0]] > nums[i]:
                stack.pop()
            j, extra = stack[-1] if stack else (len(nums), 0)
            count = j - i - 1
            if j < len(nums) and nums[j] == nums[i]:
                count += extra
            pairs += count
            stack.append((i, count))
        return pairs

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.shadowPairs([3, 1, 4, 1, 5]) == 3
        assert self.shadowPairs([6, 7, 6, 6, 7]) == 4
        assert self.shadowPairs([1, 2, 3, 4]) == 6
