# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2166.Design%20Bitset


class Bitset:
    def __init__(self, size: int):
        self.a = ['0'] * size
        self.b = ['1'] * size
        self.cnt = 0

    def fix(self, idx: int) -> None:
        if self.a[idx] == '0':
            self.a[idx] = '1'
            self.cnt += 1
        self.b[idx] = '0'

    def unfix(self, idx: int) -> None:
        if self.a[idx] == '1':
            self.a[idx] = '0'
            self.cnt -= 1
        self.b[idx] = '1'

    def flip(self) -> None:
        self.a, self.b = self.b, self.a
        self.cnt = len(self.a) - self.cnt

    def all(self) -> bool:
        return self.cnt == len(self.a)

    def one(self) -> bool:
        return self.cnt > 0

    def count(self) -> int:
        return self.cnt

    def toString(self) -> str:
        return ''.join(self.a)


class Solution:

    def run(self):
        # Time Complexity: O(n) to initialize or stringify, O(1) per other operation)
        # Space Complexity: O(n)

        obj = Bitset(5)
        obj.fix(3)
        obj.fix(1)
        obj.flip()
        assert obj.all() == False
        obj.unfix(0)
        obj.flip()
        assert obj.one() == True
        obj.unfix(0)
        assert obj.count() == 2
        assert obj.toString() == '01010'
