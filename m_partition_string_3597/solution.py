# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3597.Partition%20String


class Solution:
    def partitionString(self, s: str) -> list[str]:
        vis = set()
        ans = []
        t = ""
        for c in s:
            t += c
            if t not in vis:
                vis.add(t)
                ans.append(t)
                t = ""
        return ans

    def run(self):
        # Time Complexity: O(nsqrt{n})
        # Space Complexity: O(n)

        assert self.partitionString('abbccccd') == ['a', 'b', 'bc', 'c', 'cc', 'd']
        assert self.partitionString('aaaa') == ['a', 'aa']
