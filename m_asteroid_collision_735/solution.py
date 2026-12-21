# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0735.Asteroid%20Collision


class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stk = []
        for x in asteroids:
            if x > 0:
                stk.append(x)
            else:
                while stk and stk[-1] > 0 and stk[-1] < -x:
                    stk.pop()
                if stk and stk[-1] == -x:
                    stk.pop()
                elif not stk or stk[-1] < 0:
                    stk.append(x)
        return stk

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.asteroidCollision([5, 10, -5]) == [5, 10]
        assert self.asteroidCollision([8, -8]) == []
        assert self.asteroidCollision([10, 2, -5]) == [10]
