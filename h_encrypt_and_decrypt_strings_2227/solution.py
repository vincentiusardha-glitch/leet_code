# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2227.Encrypt%20and%20Decrypt%20Strings
from collections import Counter


class Encrypter:
    def __init__(self, keys: list[str], values: list[str], dictionary: list[str]):
        self.mp = dict(zip(keys, values))
        self.cnt = Counter(self.encrypt(v) for v in dictionary)

    def encrypt(self, word1: str) -> str:
        res = []
        for c in word1:
            if c not in self.mp:
                return ""
            res.append(self.mp[c])
        return "".join(res)

    def decrypt(self, word2: str) -> int:
        return self.cnt[word2]


class Solution:

    def run(self):
        # Time Complexity: O(L+q*w)
        # Space Complexity: O(L)

        obj = Encrypter(
            ["a", "b", "c", "d"],
            ["ei", "zf", "ei", "am"],
            ["abcd", "acbd", "adbc", "badc", "dacb", "cadb", "cbda", "abad"],
        )
        assert obj.encrypt("abcd") == "eizfeiam"
        assert obj.decrypt("eizfeiam") == 2

        obj = Encrypter(["a"], ["xy"], ["a"])
        assert obj.encrypt("a") == "xy"
