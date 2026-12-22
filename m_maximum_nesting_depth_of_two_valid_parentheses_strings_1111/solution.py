# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1111.Maximum%20Nesting%20Depth%20of%20Two%20Valid%20Parentheses%20Strings


class Solution:
    def maxDepthAfterSplit(self, seq: str) -> list[int]:
        ans = [0] * len(seq)
        x = 0
        for i, c in enumerate(seq):
            if c == "(":
                ans[i] = x & 1
                x += 1
            else:
                x -= 1
                ans[i] = x & 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        seq = "(()())"
        groups = self.maxDepthAfterSplit(seq)
        assert len(groups) == len(seq)
        depth = [0,0]
        for c, g in zip(seq, groups):
            depth[g] += 1 if c == "(" else -1
            assert 0 <= depth[g] <= 1
        assert depth == [0,0]
