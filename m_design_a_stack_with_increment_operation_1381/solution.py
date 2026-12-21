# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1381.Design%20a%20Stack%20With%20Increment%20Operation


class CustomStack:
    def __init__(self, maxSize: int):
        self.stk = [0] * maxSize
        self.add = [0] * maxSize
        self.i = 0

    def push(self, x: int) -> None:
        if self.i < len(self.stk):
            self.stk[self.i] = x
            self.i += 1

    def pop(self) -> int:
        if self.i <= 0:
            return -1
        self.i -= 1
        ans = self.stk[self.i] + self.add[self.i]
        if self.i > 0:
            self.add[self.i - 1] += self.add[self.i]
        self.add[self.i] = 0
        return ans

    def increment(self, k: int, val: int) -> None:
        i = min(k, self.i) - 1
        if i >= 0:
            self.add[i] += val


class Solution:

    def run(self):
        # Time Complexity: O(k)
        # Space Complexity: O(n)

        obj = CustomStack(3)
        obj.push(1)
        obj.push(2)
        assert obj.pop() == 2
        obj.push(2)
        obj.push(3)
        obj.push(4)
        obj.increment(5, 100)
        obj.increment(2, 100)
        assert obj.pop() == 103
        assert obj.pop() == 202
        assert obj.pop() == 201
        assert obj.pop() == -1
