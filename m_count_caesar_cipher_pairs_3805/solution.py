# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3805.Count%20Caesar%20Cipher%20Pairs
from collections import defaultdict


class Solution:
    def countPairs(self, words: list[str]) -> int:
        cnt = defaultdict(int)
        for s in words:
            t = list(s)
            k = ord("z") - ord(t[0])
            for i in range(1, len(t)):
                t[i] = chr((ord(t[i]) - ord("a") + k) % 26 + ord("a"))
            t[0] = "z"
            cnt["".join(t)] += 1
        return sum(v * (v - 1) // 2 for v in cnt.values())

    def run(self):
        # Time Complexity: O(nm)
        # Space Complexity: O(nm)

        assert self.countPairs(['fusion', 'layout']) == 1
        assert self.countPairs(['ab', 'aa', 'za', 'aa']) == 2
