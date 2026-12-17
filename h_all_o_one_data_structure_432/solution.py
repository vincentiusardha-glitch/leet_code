from collections import OrderedDict


class Bucket:
    def __init__(self, count: int):
        self.count = count
        self.keys = OrderedDict()
        self.prev = self.next = self

    def insert_after(self, count: int) -> "Bucket":
        new = Bucket(count)
        new.prev, new.next = self, self.next
        self.next.prev = new
        self.next = new
        return new


class AllOne:
    def __init__(self):
        self.head = Bucket(0)
        self.location = {}

    def _move(self, key: str, old: Bucket, new: Bucket) -> None:
        if new is self.head:
            del self.location[key]
        else:
            new.keys[key] = None
            self.location[key] = new
        if old is self.head:
            return
        del old.keys[key]
        if not old.keys:
            old.prev.next = old.next
            old.next.prev = old.prev

    def inc(self, key: str) -> None:
        old = self.location.get(key, self.head)
        new = old.next
        if new.count != old.count + 1:
            new = old.insert_after(old.count + 1)
        self._move(key, old, new)

    def dec(self, key: str) -> None:
        old = self.location[key]
        new = old.prev
        if new.count != old.count - 1:
            new = new.insert_after(old.count - 1)
        self._move(key, old, new)

    def getMaxKey(self) -> str:
        return next(iter(self.head.prev.keys), "")

    def getMinKey(self) -> str:
        return next(iter(self.head.next.keys), "")


class Solution:
    def run(self):
        # Time Complexity: O(1) expected per operation
        # Space Complexity: O(number of keys)
        counts = AllOne()
        counts.inc("a")
        counts.inc("a")
        counts.inc("b")
        assert counts.getMaxKey() == "a"
        assert counts.getMinKey() == "b"
        counts.dec("b")
        counts.dec("a")
        assert counts.getMinKey() == "a"
        counts.dec("a")
        assert counts.getMinKey() == ""
        assert counts.getMaxKey() == ""
