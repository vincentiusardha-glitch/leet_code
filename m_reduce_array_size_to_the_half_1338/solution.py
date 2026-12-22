# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1338.Reduce%20Array%20Size%20to%20The%20Half
from collections import Counter


class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        cnt = Counter(arr)
        ans = m = 0
        for _, v in cnt.most_common():
            m += v
            ans += 1
            if m * 2 >= len(arr):
                break
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.minSetSize([3, 3, 3, 3, 5, 5, 5, 2, 2, 7]) == 2
        assert self.minSetSize([7, 7, 7, 7, 7, 7]) == 1
