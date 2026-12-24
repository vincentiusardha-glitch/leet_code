# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2517.Maximum%20Tastiness%20of%20Candy%20Basket


class Solution:
    def maximumTastiness(self, price: list[int], k: int) -> int:
        def check(x: int) -> bool:
            cnt, pre = 0, -x
            for cur in price:
                if cur - pre >= x:
                    pre = cur
                    cnt += 1
            return cnt >= k

        price.sort()
        l, r = 0, price[-1] - price[0]
        while l < r:
            mid = (l + r + 1) >> 1
            if check(mid):
                l = mid
            else:
                r = mid - 1
        return l

    def run(self):
        # Time Complexity: O(n*log(n)+n*log(M))
        # Space Complexity: O(n)

        assert self.maximumTastiness([13, 5, 1, 8, 21, 2], 3) == 8
        assert self.maximumTastiness([1, 3, 1], 2) == 2
        assert self.maximumTastiness([7, 7, 7, 7], 2) == 0
