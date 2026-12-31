# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3295.Report%20Spam%20Message


class Solution:
    def reportSpam(self, message: list[str], bannedWords: list[str]) -> bool:
        s = set(bannedWords)
        return sum(w in s for w in message) >= 2

    def run(self):
        # Time Complexity: O((n+m)|w|)
        # Space Complexity: O(m|w|)

        assert self.reportSpam(['hello', 'world', 'leetcode'], ['world', 'hello']) == True
        assert self.reportSpam(['hello', 'programming', 'fun'], ['world', 'programming', 'leetcode']) == False
