# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0779.K-th%20Symbol%20in%20Grammar


class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        if n == 1:
            return 0
        if k <= (1 << (n - 2)):
            return self.kthGrammar(n - 1, k)
        return self.kthGrammar(n - 1, k - (1 << (n - 2))) ^ 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.kthGrammar(1, 1) == 0
        assert self.kthGrammar(2, 1) == 0
        assert self.kthGrammar(2, 2) == 1
