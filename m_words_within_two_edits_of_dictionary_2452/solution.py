# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2452.Words%20Within%20Two%20Edits%20of%20Dictionary


class Solution:
    def twoEditWords(self, queries: list[str], dictionary: list[str]) -> list[str]:
        ans = []
        for s in queries:
            for t in dictionary:
                if sum(a != b for a, b in zip(s, t)) < 3:
                    ans.append(s)
                    break
        return ans

    def run(self):
        # Time Complexity: O(n*m*L)
        # Space Complexity: O(m)

        assert self.twoEditWords(['word', 'note', 'ants', 'wood'], ['wood', 'joke', 'moat']) == ['word', 'note', 'wood']
        assert self.twoEditWords(['yes'], ['not']) == []
