from collections import Counter, defaultdict, deque
from functools import cache


class Solution:
    def minStickers(self, stickers: list[str], target: str) -> int:
        stock = list(map(Counter, stickers))

        @cache
        def solve(rest: str) -> int:
            if not rest:
                return 0
            need = Counter(rest)
            best = len(target) + 1
            for sticker in stock:
                if sticker[rest[0]]:
                    tail = "".join(sorted((need - sticker).elements()))
                    best = min(best, 1 + solve(tail))
            return best

        count = solve(target)
        return count if count <= len(target) else -1

    def run(self):
        # Time Complexity: O(2^n * stickers * (n log(n+1)+10))
        # Space Complexity: O(n * 2^n + stickers * 10)

        assert self.minStickers(["with", "example", "science"], "thehat") == 3
        assert self.minStickers(["a"], "z") == -1
        assert self.minStickers(["ab"], "aab") == 2
