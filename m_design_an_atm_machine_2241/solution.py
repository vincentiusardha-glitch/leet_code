# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2241.Design%20an%20ATM%20Machine


class ATM:
    def __init__(self):
        self.d = [20, 50, 100, 200, 500]
        self.m = len(self.d)
        self.cnt = [0] * self.m

    def deposit(self, banknotesCount: list[int]) -> None:
        for i, x in enumerate(banknotesCount):
            self.cnt[i] += x

    def withdraw(self, amount: int) -> list[int]:
        ans = [0] * self.m
        for i in reversed(range(self.m)):
            ans[i] = min(amount // self.d[i], self.cnt[i])
            amount -= ans[i] * self.d[i]
        if amount > 0:
            return [-1]
        for i, x in enumerate(ans):
            self.cnt[i] -= x
        return ans


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        obj = ATM()
        obj.deposit([0, 0, 1, 2, 1])
        assert obj.withdraw(600) == [0, 0, 1, 0, 1]
        obj.deposit([0, 1, 0, 1, 1])
        assert obj.withdraw(600) == [-1]
        assert obj.withdraw(550) == [0, 1, 0, 0, 1]
