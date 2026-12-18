# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2321.Maximum%20Score%20Of%20Spliced%20Array


class Solution:
    def maximumsSplicedArray(self, nums1: list[int], nums2: list[int]) -> int:
        def f(nums1, nums2):
            d = [a - b for a, b in zip(nums1, nums2)]
            t = mx = d[0]
            for v in d[1:]:
                if t > 0:
                    t += v
                else:
                    t = v
                mx = max(mx, t)
            return mx

        s1, s2 = sum(nums1), sum(nums2)
        return max(s2 + f(nums1, nums2), s1 + f(nums2, nums1))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumsSplicedArray([60, 60, 60], [10, 90, 10]) == 210
        assert (
            self.maximumsSplicedArray([20, 40, 20, 70, 30], [50, 20, 50, 40, 20]) == 220
        )
        assert self.maximumsSplicedArray([7, 11, 13], [1, 1, 1]) == 31
