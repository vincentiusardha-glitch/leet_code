# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1231.Divide%20Chocolate


class Solution:
    def maximizeSweetness(self, sweetness: list[int], k: int) -> int:
        def check(x: int) -> bool:
            s = cnt = 0
            for v in sweetness:
                s += v
                if s >= x:
                    s = 0
                    cnt += 1
            return cnt > k

        l, r = 0, sum(sweetness)
        while l < r:
            mid = (l + r + 1) >> 1
            if check(mid):
                l = mid
            else:
                r = mid - 1
        return l

    def run(self):
        # Time Complexity: O(n* log S)
        # Space Complexity: O(1)

        assert self.maximizeSweetness([1, 2, 3, 4, 5, 6, 7, 8, 9], 5) == 6
        assert self.maximizeSweetness([5, 6, 7, 8, 9, 1, 2, 3, 4], 8) == 1
        assert self.maximizeSweetness([1, 2, 2, 1, 2, 2, 1, 2, 2], 2) == 5
