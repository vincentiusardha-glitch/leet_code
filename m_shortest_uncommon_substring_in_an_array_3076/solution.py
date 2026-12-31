# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3076.Shortest%20Uncommon%20Substring%20in%20an%20Array


class Solution:
    def shortestSubstrings(self, arr: list[str]) -> list[str]:
        ans = [""] * len(arr)
        for i, s in enumerate(arr):
            m = len(s)
            for j in range(1, m + 1):
                for l in range(m - j + 1):
                    sub = s[l : l + j]
                    if not ans[i] or ans[i] > sub:
                        if all(k == i or sub not in t for k, t in enumerate(arr)):
                            ans[i] = sub
                if ans[i]:
                    break
        return ans

    def run(self):
        # Time Complexity: O(n^2m^4)
        # Space Complexity: O(m)

        assert self.shortestSubstrings(['cab', 'ad', 'bad', 'c']) == ['ab', '', 'ba', '']
        assert self.shortestSubstrings(['abc', 'bcd', 'abcd']) == ['', '', 'abcd']
