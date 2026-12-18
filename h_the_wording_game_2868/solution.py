# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2868.The%20Wording%20Game


class Solution:
    def canAliceWin(self, a: list[str], b: list[str]) -> bool:
        i, j, k = 1, 0, 1
        w = a[0]
        while 1:
            if k:
                if j == len(b):
                    return True
                if (b[j][0] == w[0] and b[j] > w) or ord(b[j][0]) - ord(w[0]) == 1:
                    w = b[j]
                    k ^= 1
                j += 1
            else:
                if i == len(a):
                    return False
                if (a[i][0] == w[0] and a[i] > w) or ord(a[i][0]) - ord(w[0]) == 1:
                    w = a[i]
                    k ^= 1
                i += 1

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(1)

        assert self.canAliceWin(["avokado", "dabar"], ["brazil"]) == False
        assert (
            self.canAliceWin(
                ["ananas", "atlas", "banana"], ["albatros", "cikla", "nogomet"]
            )
            == True
        )
        assert self.canAliceWin(["hrvatska", "zastava"], ["bijeli", "galeb"]) == True
