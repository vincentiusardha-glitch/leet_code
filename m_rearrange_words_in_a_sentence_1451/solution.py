# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1451.Rearrange%20Words%20in%20a%20Sentence


class Solution:
    def arrangeWords(self, text: str) -> str:
        words = text.split()
        words[0] = words[0].lower()
        words.sort(key=len)
        words[0] = words[0].title()
        return " ".join(words)

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.arrangeWords('Leetcode is cool') == 'Is cool leetcode'
        assert self.arrangeWords('Keep calm and code on') == 'On and keep calm code'
        assert self.arrangeWords('To be or not to be') == 'To be or to be not'
