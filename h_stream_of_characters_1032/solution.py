# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1032.Stream%20of%20Characters


class Trie:
    def __init__(self):
        self.children = [None] * 26
        self.is_end = False

    def insert(self, w: str):
        node = self
        for c in w[::-1]:
            idx = ord(c) - ord("a")
            if node.children[idx] is None:
                node.children[idx] = Trie()
            node = node.children[idx]
        node.is_end = True

    def search(self, w: list[str]) -> bool:
        node = self
        for c in w[::-1]:
            idx = ord(c) - ord("a")
            if node.children[idx] is None:
                return False
            node = node.children[idx]
            if node.is_end:
                return True
        return False


class StreamChecker:
    def __init__(self, words: list[str]):
        self.trie = Trie()
        self.cs = []
        self.limit = 201
        for w in words:
            self.trie.insert(w)

    def query(self, letter: str) -> bool:
        self.cs.append(letter)
        return self.trie.search(self.cs[-self.limit :])


class Solution:

    def run(self):
        # Time Complexity: O(L+q*w)
        # Space Complexity: O(L+q)

        obj = StreamChecker(["cd", "f", "kl"])
        assert obj.query("a") is False
        assert obj.query("b") is False
        assert obj.query("c") is False
        assert obj.query("d") is True
        assert obj.query("e") is False
        assert obj.query("f") is True
        assert obj.query("g") is False
        assert obj.query("h") is False
        assert obj.query("i") is False
        assert obj.query("j") is False
        assert obj.query("k") is False
        assert obj.query("l") is True
        assert StreamChecker(["a"]).query("a") is True
