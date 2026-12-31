# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3752.Lexicographically%20Smallest%20Negated%20Permutation%20that%20Sums%20to%20Target


class Solution:
    def lexSmallestNegatedPerm(self, n: int, target: int) -> list[int]:
        total = n * (n + 1) // 2
        if abs(target) > total or (total - target) % 2:
            return []
        need = (total - target) // 2
        neg, pos = [], []
        for x in range(n, 0, -1):
            if x <= need:
                neg.append(-x)
                need -= x
            else:
                pos.append(x)
        return neg + pos[::-1]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.lexSmallestNegatedPerm(3, 0) == [-3, 1, 2]
        assert self.lexSmallestNegatedPerm(1, 10000000000) == []
