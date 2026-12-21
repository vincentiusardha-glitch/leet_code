# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0698.Partition%20to%20K%20Equal%20Sum%20Subsets


class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        def dfs(i: int) -> bool:
            if i == len(nums):
                return True
            for j in range(k):
                if j and cur[j] == cur[j - 1]:
                    continue
                cur[j] += nums[i]
                if cur[j] <= s and dfs(i + 1):
                    return True
                cur[j] -= nums[i]
            return False

        s, mod = divmod(sum(nums), k)
        if mod:
            return False
        cur = [0] * k
        nums.sort(reverse=True)
        return dfs(0)

    def run(self):
        # Time Complexity: O(k^n)
        # Space Complexity: O(n+k)

        assert self.canPartitionKSubsets([4, 3, 2, 3, 5, 2, 1], 4) == True
        assert self.canPartitionKSubsets([1, 2, 3, 4], 3) == False
