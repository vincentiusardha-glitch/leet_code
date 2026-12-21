# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0904.Fruit%20Into%20Baskets
from collections import Counter


class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        cnt = Counter()
        ans = j = 0
        for i, x in enumerate(fruits):
            cnt[x] += 1
            while len(cnt) > 2:
                y = fruits[j]
                cnt[y] -= 1
                if cnt[y] == 0:
                    cnt.pop(y)
                j += 1
            ans = max(ans, i - j + 1)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.totalFruit([1, 2, 1]) == 3
        assert self.totalFruit([0, 1, 2, 2]) == 3
        assert self.totalFruit([1, 2, 3, 2, 2]) == 4
