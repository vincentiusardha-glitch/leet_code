# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1601.Maximum%20Number%20of%20Achievable%20Transfer%20Requests


class Solution:
    def maximumRequests(self, n: int, requests: list[list[int]]) -> int:
        def check(mask: int) -> bool:
            cnt = [0] * n
            for i, (f, t) in enumerate(requests):
                if mask >> i & 1:
                    cnt[f] -= 1
                    cnt[t] += 1
            return all(v == 0 for v in cnt)

        ans = 0
        for mask in range(1 << len(requests)):
            cnt = mask.bit_count()
            if ans < cnt and check(mask):
                ans = cnt
        return ans

    def run(self):
        # Time Complexity: O(n*2^m)
        # Space Complexity: O(n)

        assert (
            self.maximumRequests(5, [[0, 1], [1, 0], [0, 1], [1, 2], [2, 0], [3, 4]])
            == 5
        )
        assert self.maximumRequests(3, [[0, 0], [1, 2], [2, 1]]) == 3
        assert self.maximumRequests(4, [[0, 3], [3, 1], [1, 2], [2, 0]]) == 4
