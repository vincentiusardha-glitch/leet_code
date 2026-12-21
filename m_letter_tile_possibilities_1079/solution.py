# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1079.Letter%20Tile%20Possibilities
from collections import Counter


class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        def dfs(cnt: Counter) -> int:
            ans = 0
            for i, x in cnt.items():
                if x > 0:
                    ans += 1
                    cnt[i] -= 1
                    ans += dfs(cnt)
                    cnt[i] += 1
            return ans

        cnt = Counter(tiles)
        return dfs(cnt)

    def run(self):
        # Time Complexity: O(n*n!)
        # Space Complexity: O(n)

        assert self.numTilePossibilities('AAB') == 8
        assert self.numTilePossibilities('AAABBC') == 188
        assert self.numTilePossibilities('V') == 1
