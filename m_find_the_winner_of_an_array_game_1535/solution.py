# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1535.Find%20the%20Winner%20of%20an%20Array%20Game


class Solution:
    def getWinner(self, arr: list[int], k: int) -> int:
        mx = arr[0]
        cnt = 0
        for x in arr[1:]:
            if mx < x:
                mx = x
                cnt = 1
            else:
                cnt += 1
            if cnt == k:
                break
        return mx

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.getWinner([2, 1, 3, 5, 4, 6, 7], 2) == 5
        assert self.getWinner([3, 2, 1], 10) == 3
