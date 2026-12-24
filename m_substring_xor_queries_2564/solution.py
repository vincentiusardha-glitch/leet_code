# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2564.Substring%20XOR%20Queries


class Solution:
    def substringXorQueries(self, s: str, queries: list[list[int]]) -> list[list[int]]:
        d = {}
        n = len(s)
        for i in range(n):
            x = 0
            for j in range(32):
                if i + j >= n:
                    break
                x = x << 1 | int(s[i + j])
                if x not in d:
                    d[x] = [i, i + j]
                if x == 0:
                    break
        return [d.get(first ^ second, [-1, -1]) for first, second in queries]

    def run(self):
        # Time Complexity: O(nlog(M)+m)
        # Space Complexity: O(nlog(M))

        assert self.substringXorQueries('101101', [[0, 5], [1, 2]]) == [[0, 2], [2, 3]]
        assert self.substringXorQueries('0101', [[12, 8]]) == [[-1, -1]]
        assert self.substringXorQueries('1', [[4, 5]]) == [[0, 0]]
