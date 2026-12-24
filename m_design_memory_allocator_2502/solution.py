# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2502.Design%20Memory%20Allocator


class Allocator:
    def __init__(self, n: int):
        self.m = [0] * n

    def allocate(self, size: int, mID: int) -> int:
        cnt = 0
        for i, v in enumerate(self.m):
            if v:
                cnt = 0
            else:
                cnt += 1
                if cnt == size:
                    self.m[i - size + 1 : i + 1] = [mID] * size
                    return i - size + 1
        return -1

    def freeMemory(self, mID: int) -> int:
        ans = 0
        for i, v in enumerate(self.m):
            if v == mID:
                self.m[i] = 0
                ans += 1
        return ans


class Solution:

    def run(self):
        # Time Complexity: O(nq)
        # Space Complexity: O(n)

        obj = Allocator(10)
        assert obj.allocate(1, 1) == 0
        assert obj.allocate(1, 2) == 1
        assert obj.allocate(1, 3) == 2
        assert obj.freeMemory(2) == 1
        assert obj.allocate(3, 4) == 3
        assert obj.allocate(1, 1) == 1
        assert obj.allocate(1, 1) == 6
        assert obj.freeMemory(1) == 3
        assert obj.allocate(10, 2) == -1
        assert obj.freeMemory(7) == 0
