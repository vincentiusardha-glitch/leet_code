# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0970.Powerful%20Integers


class Solution:
    def powerfulIntegers(self, x: int, y: int, bound: int) -> list[int]:
        ans = set()
        a = 1
        while a <= bound:
            b = 1
            while a + b <= bound:
                ans.add(a + b)
                b *= y
                if y == 1:
                    break
            if x == 1:
                break
            a *= x
        return list(ans)

    def run(self):
        # Time Complexity: O(log(b+1)^2)
        # Space Complexity: O(log(b+1)^2)

        assert sorted(self.powerfulIntegers(2, 3, 10)) == sorted([2, 3, 4, 5, 7, 9, 10])
        assert sorted(self.powerfulIntegers(3, 5, 15)) == sorted([2, 4, 6, 8, 10, 14])
