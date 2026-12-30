# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3799.Word%20Squares%20II


class Solution:
    def wordSquares(self, words: list[str]) -> list[list[str]]:
        words.sort()
        n = len(words)
        ans = []
        for i in range(n):
            top = words[i]
            for j in range(n):
                if j != i:
                    left = words[j]
                    for k in range(n):
                        if k != j and k != i:
                            right = words[k]
                            for h in range(n):
                                if h != k and h != j and h != i:
                                    bottom = words[h]
                                    if (
                                        top[0] == left[0]
                                        and top[3] == right[0]
                                        and bottom[0] == left[3]
                                        and bottom[3] == right[3]
                                    ):
                                        ans.append([top, left, right, bottom])
        return ans

    def run(self):
        # Time Complexity: O(n^4)
        # Space Complexity: O(n^4)

        assert self.wordSquares(['able', 'area', 'echo', 'also']) == [['able', 'area', 'echo', 'also'], ['area', 'able', 'also', 'echo']]
        assert self.wordSquares(['code', 'cafe', 'eden', 'edge']) == []
