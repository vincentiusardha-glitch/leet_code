# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2350.Shortest%20Impossible%20Sequence%20of%20Rolls


class Solution:
    def shortestSequence(self, rolls: list[int], k: int) -> int:
        ans = 1
        s = set()
        for v in rolls:
            s.add(v)
            if len(s) == k:
                ans += 1
                s.clear()
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(k)

        assert self.shortestSequence([4, 2, 1, 2, 3, 3, 2, 4, 1], 4) == 3
        assert self.shortestSequence([1, 1, 2, 2], 2) == 2
        assert self.shortestSequence([1, 1, 3, 2, 2, 2, 3, 3], 4) == 1
