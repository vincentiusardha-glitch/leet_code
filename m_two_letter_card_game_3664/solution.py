# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3664.Two-Letter%20Card%20Game
from collections import Counter


class Solution:
    def score(self, cards: list[str], x: str) -> int:
        count = Counter(cards)
        both = count[x + x]
        sides = []
        for i in range(2):
            counts = [v for card, v in count.items() if card[i] == x and card[1 - i] != x]
            sides.append((sum(counts), max(counts, default=0)))

        def pairs(i: int, extra: int) -> int:
            total, largest = sides[i]
            return min((total + extra) // 2, total + extra - max(largest, extra))

        return max(pairs(0, a) + pairs(1, both - a) for a in range(both + 1))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.score(['aa', 'ab', 'ba', 'ac'], 'a') == 2
        assert self.score(['aa', 'ab', 'ba'], 'a') == 1
        assert self.score(['aa', 'ab', 'ba', 'ac'], 'b') == 0
