# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1797.Design%20Authentication%20Manager
from collections import defaultdict


class AuthenticationManager:
    def __init__(self, timeToLive: int):
        self.t = timeToLive
        self.d = defaultdict(int)

    def generate(self, tokenId: str, currentTime: int) -> None:
        self.d[tokenId] = currentTime + self.t

    def renew(self, tokenId: str, currentTime: int) -> None:
        if self.d[tokenId] <= currentTime:
            return
        self.d[tokenId] = currentTime + self.t

    def countUnexpiredTokens(self, currentTime: int) -> int:
        return sum(exp > currentTime for exp in self.d.values())


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = AuthenticationManager(5)
        obj.renew('aaa', 1)
        obj.generate('aaa', 2)
        assert obj.countUnexpiredTokens(6) == 1
        obj.generate('bbb', 7)
        obj.renew('aaa', 8)
        obj.renew('bbb', 10)
        assert obj.countUnexpiredTokens(15) == 0
