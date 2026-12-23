# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2075.Decode%20the%20Slanted%20Ciphertext


class Solution:
    def decodeCiphertext(self, encodedText: str, rows: int) -> str:
        ans = []
        cols = len(encodedText) // rows
        for j in range(cols):
            x, y = 0, j
            while x < rows and y < cols:
                ans.append(encodedText[x * cols + y])
                x, y = x + 1, y + 1
        return ''.join(ans).rstrip()

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.decodeCiphertext('ch   ie   pr', 3) == 'cipher'
        assert self.decodeCiphertext('iveo    eed   l te   olc', 4) == 'i love leetcode'
        assert self.decodeCiphertext('coding', 1) == 'coding'
