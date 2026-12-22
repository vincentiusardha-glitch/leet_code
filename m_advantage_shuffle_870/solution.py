# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0870.Advantage%20Shuffle


class Solution:
    def advantageCount(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1.sort()
        t = sorted((v, i) for i, v in enumerate(nums2))
        n = len(nums2)
        ans = [0] * n
        i, j = 0, n - 1
        for v in nums1:
            if v <= t[i][0]:
                ans[t[j][1]] = v
                j -= 1
            else:
                ans[t[i][1]] = v
                i += 1
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        nums = self.advantageCount([2,7,11,15], [1,10,4,11])
        assert sorted(nums) == [2,7,11,15] and all(a > b for a,b in zip(nums,[1,10,4,11]))
