# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2043.Simple%20Bank%20System


class Bank:
    def __init__(self, balance: list[int]):
        self.balance = balance
        self.n = len(balance)

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if account1 > self.n or account2 > self.n or self.balance[account1 - 1] < money:
            return False
        self.balance[account1 - 1] -= money
        self.balance[account2 - 1] += money
        return True

    def deposit(self, account: int, money: int) -> bool:
        if account > self.n:
            return False
        self.balance[account - 1] += money
        return True

    def withdraw(self, account: int, money: int) -> bool:
        if account > self.n or self.balance[account - 1] < money:
            return False
        self.balance[account - 1] -= money
        return True


class Solution:

    def run(self):
        # Time Complexity: O(q)
        # Space Complexity: O(1)

        obj = Bank([10, 100, 20, 50, 30])
        assert obj.withdraw(3, 10) == True
        assert obj.transfer(5, 1, 20) == True
        assert obj.deposit(5, 20) == True
        assert obj.transfer(3, 4, 15) == False
        assert obj.withdraw(10, 50) == False
