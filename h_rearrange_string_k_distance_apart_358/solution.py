from heapq import heappop, heappush, heapify
from collections import Counter, defaultdict, deque


class Solution:
    def rearrangeString(self, s: str, k: int) -> str:
        available = [(-count, c) for c, count in Counter(s).items()]
        heapify(available)
        waiting = deque()
        result = []
        for i in range(len(s)):
            if waiting and waiting[0][0] <= i:
                _, freq, c = waiting.popleft()
                heappush(available, (freq, c))
            if not available:
                return ""
            freq, c = heappop(available)
            result.append(c)
            if freq < -1:
                waiting.append((i + k, freq + 1, c))
        return "".join(result)

    def run(self):
        # Time Complexity: O(n log A) for alphabet size A
        # Space Complexity: O(A) excluding the output buffer

        assert self.rearrangeString("aabbcc", 3) == "abcabc"
        assert self.rearrangeString("aaabc", 3) == ""
        assert self.rearrangeString("aa", 0) == "aa"
