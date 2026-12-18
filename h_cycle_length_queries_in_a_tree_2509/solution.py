# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2509.Cycle%20Length%20Queries%20in%20a%20Tree


class Solution:
    def cycleLengthQueries(self, n: int, queries: list[list[int]]) -> list[int]:
        ans = []
        for a, b in queries:
            t = 1
            while a != b:
                if a > b:
                    a >>= 1
                else:
                    b >>= 1
                t += 1
            ans.append(t)
        return ans

    def run(self):
        # Time Complexity: O(q* log V)
        # Space Complexity: O(q)

        assert self.cycleLengthQueries(3, [[5, 3], [4, 7], [2, 3]]) == [4, 5, 3]
        assert self.cycleLengthQueries(2, [[1, 2]]) == [2]
