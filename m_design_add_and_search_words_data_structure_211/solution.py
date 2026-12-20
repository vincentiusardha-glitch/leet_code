# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0211.Design%20Add%20and%20Search%20Words%20Data%20Structure


class Trie:
    def __init__(self):
        self.children = [None] * 26
        self.is_end = False


class WordDictionary:
    def __init__(self):
        self.trie = Trie()

    def addWord(self, word: str) -> None:
        node = self.trie
        for c in word:
            idx = ord(c) - ord('a')
            if node.children[idx] is None:
                node.children[idx] = Trie()
            node = node.children[idx]
        node.is_end = True

    def search(self, word: str) -> bool:
        def search(word, node):
            for i in range(len(word)):
                c = word[i]
                idx = ord(c) - ord('a')
                if c != '.' and node.children[idx] is None:
                    return False
                if c == '.':
                    for child in node.children:
                        if child is not None and search(word[i + 1 :], child):
                            return True
                    return False
                node = node.children[idx]
            return node.is_end

        return search(word, self.trie)


class Solution:

    def run(self):
        # Time Complexity: O(L*26^L)
        # Space Complexity: O(total_letters)

        obj = WordDictionary()
        obj.addWord('bad')
        obj.addWord('dad')
        obj.addWord('mad')
        assert obj.search('pad') == False
        assert obj.search('bad') == True
        assert obj.search('.ad') == True
        assert obj.search('b..') == True
