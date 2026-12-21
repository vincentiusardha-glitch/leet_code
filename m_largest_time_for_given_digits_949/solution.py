# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0949.Largest%20Time%20for%20Given%20Digits


class Solution:
    def largestTimeFromDigits(self, arr: list[int]) -> str:
        cnt = [0] * 10
        for v in arr:
            cnt[v] += 1
        for h in range(23, -1, -1):
            for m in range(59, -1, -1):
                t = [0] * 10
                t[h // 10] += 1
                t[h % 10] += 1
                t[m // 10] += 1
                t[m % 10] += 1
                if cnt == t:
                    return f'{h:02}:{m:02}'
        return ''

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.largestTimeFromDigits([1, 2, 3, 4]) == '23:41'
        assert self.largestTimeFromDigits([5, 5, 5, 5]) == ''
