# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1813.Sentence%20Similarity%20III


class Solution:
    def areSentencesSimilar(self, sentence1: str, sentence2: str) -> bool:
        words1, words2 = sentence1.split(), sentence2.split()
        m, n = len(words1), len(words2)
        if m < n:
            words1, words2 = words2, words1
            m, n = n, m
        i = j = 0
        while i < n and words1[i] == words2[i]:
            i += 1
        while j < n and words1[m - 1 - j] == words2[n - 1 - j]:
            j += 1
        return i + j >= n

    def run(self):
        # Time Complexity: O(L)
        # Space Complexity: O(L)

        assert self.areSentencesSimilar('My name is Haley', 'My Haley') == True
        assert self.areSentencesSimilar('of', 'A lot of words') == False
        assert self.areSentencesSimilar('Eating right now', 'Eating') == True
