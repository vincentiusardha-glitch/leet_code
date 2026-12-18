from heapq import heappop, heappush


class VideoSharingPlatform:
    def __init__(self):
        self.free = []
        self.videos = {}
        self.stats = {}

    def upload(self, video: str) -> int:
        idx = heappop(self.free) if self.free else len(self.videos)
        self.videos[idx] = video
        self.stats[idx] = [0, 0, 0]
        return idx

    def remove(self, videoId: int) -> None:
        if videoId in self.videos:
            del self.videos[videoId], self.stats[videoId]
            heappush(self.free, videoId)

    def watch(self, videoId: int, startMinute: int, endMinute: int) -> str:
        if videoId not in self.videos:
            return "-1"
        self.stats[videoId][2] += 1
        return self.videos[videoId][startMinute : endMinute + 1]

    def like(self, videoId: int) -> None:
        if videoId in self.stats:
            self.stats[videoId][0] += 1

    def dislike(self, videoId: int) -> None:
        if videoId in self.stats:
            self.stats[videoId][1] += 1

    def getLikesAndDislikes(self, videoId: int) -> list[int]:
        return self.stats.get(videoId, [-1])[:2]

    def getViews(self, videoId: int) -> int:
        return self.stats.get(videoId, [-1])[-1]


class Solution:

    def run(self):
        # Time Complexity: O(L+q log q)
        # Space Complexity: O(L+q)

        obj = VideoSharingPlatform()
        assert obj.upload("123") == 0
        assert obj.upload("456") == 1
        obj.remove(4)
        obj.remove(0)
        assert obj.upload("789") == 0
        assert obj.watch(1, 0, 5) == "456"
        assert obj.watch(1, 0, 1) == "45"
        obj.like(1)
        obj.dislike(1)
        obj.dislike(1)
        assert obj.getLikesAndDislikes(1) == [1, 2]
        assert obj.getViews(1) == 2
