# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2424.Longest%20Uploaded%20Prefix


class LUPrefix:
    def __init__(self, n: int):
        self.r = 0
        self.s = set()

    def upload(self, video: int) -> None:
        self.s.add(video)
        while self.r + 1 in self.s:
            self.r += 1

    def longest(self) -> int:
        return self.r


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = LUPrefix(4)
        obj.upload(3)
        assert obj.longest() == 0
        obj.upload(1)
        assert obj.longest() == 1
        obj.upload(2)
        assert obj.longest() == 3
