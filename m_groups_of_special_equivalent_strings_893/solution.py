# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0893.Groups%20of%20Special-Equivalent%20Strings


class Solution:
    def numSpecialEquivGroups(self, words: list[str]) -> int:
        s = {''.join(sorted(word[::2]) + sorted(word[1::2])) for word in words}
        return len(s)

    def run(self):
        # Time Complexity: O(n*L*log(L))
        # Space Complexity: O(n*L)

        assert self.numSpecialEquivGroups(['abcd', 'cdab', 'cbad', 'xyzz', 'zzxy', 'zzyx']) == 3
        assert self.numSpecialEquivGroups(['abc', 'acb', 'bac', 'bca', 'cab', 'cba']) == 3
