from collections import Counter


class Solution:
    def beautifulSubstrings(self, s: str, k: int) -> int:
        # Equal balance requires an even length 2v with k dividing v squared.
        step = 1
        while step * step % k:
            step += 1
        counts = Counter({(0, 0): 1})
        balance = answer = 0
        for i, c in enumerate(s, 1):
            balance += 1 if c in "aeiou" else -1
            key = balance, i % (2 * step)
            answer += counts[key]
            counts[key] += 1
        return answer

    def run(self):
        # Time Complexity: O(n+k)
        # Space Complexity: O(n)

        assert self.beautifulSubstrings("baeyh", 2) == 2
        assert self.beautifulSubstrings("abba", 1) == 3
        assert self.beautifulSubstrings("bcdf", 1) == 0
