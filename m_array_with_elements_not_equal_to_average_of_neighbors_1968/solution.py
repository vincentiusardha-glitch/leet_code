# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1968.Array%20With%20Elements%20Not%20Equal%20to%20Average%20of%20Neighbors


class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        nums.sort()
        n = len(nums)
        m = (n + 1) // 2
        ans = []
        for i in range(m):
            ans.append(nums[i])
            if i + m < n:
                ans.append(nums[i + m])
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        for nums in [[1, 2, 3, 4, 5], [6, 2, 0, 9, 7]]:
            result = self.rearrangeArray(nums[:])
            assert sorted(result) == sorted(nums)
            assert all(a + c != 2 * b for a, b, c in zip(result, result[1:], result[2:]))
