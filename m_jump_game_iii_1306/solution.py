# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1306.Jump%20Game%20III
from collections import deque


class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        q = deque([start])
        seen = {start}
        while q:
            i = q.popleft()
            if arr[i] == 0:
                return True
            x = arr[i]
            for j in (i + x, i - x):
                if 0 <= j < len(arr) and j not in seen:
                    seen.add(j)
                    q.append(j)
        return False

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.canReach([4, 2, 3, 0, 3, 1, 2], 5) == True
        assert self.canReach([4, 2, 3, 0, 3, 1, 2], 0) == True
        assert self.canReach([3, 0, 2, 1, 2], 2) == False
        assert self.canReach([2, 0, 2, 1, 2, 2], 5) == False
