# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1348.Tweet%20Counts%20Per%20Frequency
from collections import defaultdict
from sortedcontainers import SortedList


class TweetCounts:
    def __init__(self):
        self.d = {"minute": 60, "hour": 3600, "day": 86400}
        self.data = defaultdict(SortedList)

    def recordTweet(self, tweetName: str, time: int) -> None:
        self.data[tweetName].add(time)

    def getTweetCountsPerFrequency(
        self, freq: str, tweetName: str, startTime: int, endTime: int
    ) -> list[int]:
        f = self.d[freq]
        tweets = self.data[tweetName]
        t = startTime
        ans = []
        while t <= endTime:
            l = tweets.bisect_left(t)
            r = tweets.bisect_left(min(t + f, endTime + 1))
            ans.append(r - l)
            t += f
        return ans


class Solution:

    def run(self):
        # Time Complexity: ~O(log(n+1)) per insert, O(b * log(n+2)) per query
        # Space Complexity: O(n+b) for n stored records and b output buckets

        obj = TweetCounts()
        obj.recordTweet('tweet3', 0)
        obj.recordTweet('tweet3', 60)
        obj.recordTweet('tweet3', 10)
        assert obj.getTweetCountsPerFrequency('minute', 'tweet3', 0, 59) == [2]
        assert obj.getTweetCountsPerFrequency('minute', 'tweet3', 0, 60) == [2, 1]
        obj.recordTweet('tweet3', 120)
        assert obj.getTweetCountsPerFrequency('hour', 'tweet3', 0, 210) == [4]
