# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2284.Sender%20With%20Largest%20Word%20Count
from collections import Counter


class Solution:
    def largestWordCount(self, messages: list[str], senders: list[str]) -> str:
        cnt = Counter()
        for message, sender in zip(messages, senders):
            cnt[sender] += message.count(" ") + 1
        ans = senders[0]
        for k, v in cnt.items():
            if cnt[ans] < v or (cnt[ans] == v and ans < k):
                ans = k
        return ans

    def run(self):
        # Time Complexity: O(n+L)
        # Space Complexity: O(n)

        assert self.largestWordCount(['Hello userTwooo', 'Hi userThree', 'Wonderful day Alice', 'Nice day userThree'], ['Alice', 'userTwo', 'userThree', 'Alice']) == 'Alice'
        assert self.largestWordCount(['How is leetcode for everyone', 'Leetcode is useful for practice'], ['Bob', 'Charlie']) == 'Charlie'
